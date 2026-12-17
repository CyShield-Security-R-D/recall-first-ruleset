"""Investigation evaluation (M4): frozen arms over frozen cases, then scoring and a report.

Protocol: docs/eval/PROTOCOL.md. Contracts: vygl.eval-cases/1, vygl.eval-config/1.

A run re-scans each case's tree with the case's rule, reproduces the finding at the
case locator (an unreproduced finding is an operational failure that stays in the
denominator), collects evidence per arm strategy under the configured budget, and
assesses it per arm. Nothing from the case record reaches a model: the request is
built from the reproduced finding, the rule, the knowledge base and evidence read
from the tree. A guard refuses any request that contains the case id or the
tree's absolute path. The guard catches runner mistakes; it is not a claim that
labels cannot leak through repository content, which is flagged separately.

Scoring is a pure function of the run directory. The primary outcome (correct
investigations per assigned case) is defined only on adjudicated cases. Wrong
dismissals and unsupported vulnerability claims need only the truth status, so they
are reported for every case.

Offline providers (none, authored, scripted, replay) exercise the plumbing. Their
results are labelled as such and are never a measurement of a model.
"""
from __future__ import annotations

import collections
import datetime as _dt
import gzip
import json
import math
import os
import random
import subprocess

import yaml

from .. import __version__, contracts
from .. import engine as E
from .. import runner
from ..assess import assess, base_conditions, load_prompt, render_prompt
from ..evidence import Budget
from ..hashing import digest, files_digest, git_blob_id, sha256_file
from ..knowledge import KnowledgeBase
from ..providers import PRICES, ModelRequest, ModelResponse, Provider, ProviderError

RUNNER_VERSION = "vygl-rules.eval-investigation/1"
PROTOCOL = "docs/eval/PROTOCOL.md"

ARMS = {
    "A": {"label": "structured finding, rule-directed evidence",
          "prompt": "structured.v1", "strategy": "rule-directed", "model": True},
    "B": {"label": "conventional finding, rule-directed evidence",
          "prompt": "conventional.v1", "strategy": "rule-directed", "model": True},
    "C": {"label": "structured finding, generic evidence",
          "prompt": "structured.v1", "strategy": "generic", "model": True},
    "D": {"label": "structured finding, fixed local window",
          "prompt": "structured.v1", "strategy": "fixed-local", "model": True},
    "E": {"label": "deterministic filtering, rule-directed evidence, no model",
          "prompt": None, "strategy": "rule-directed", "model": False},
}
COMPARISONS = [("Q1", "A", "B", "conventional vs structured finding"),
               ("Q2", "A", "C", "generic vs rule-directed retrieval"),
               ("Q3", "A", "D", "fixed local vs gathered context"),
               ("Q4", "A", "E", "deterministic filtering vs AI assessment")]
VERDICTS = ("vulnerable", "not_vulnerable", "not_applicable", "unresolved")
DISMISSALS = ("not_vulnerable", "not_applicable")
SMALLEST_USEFUL = 0.10      # PROTOCOL.md section 6
WD_MARGIN = 0.02
PLANNING_PSI = 0.30
BOOTSTRAP = 10_000
SEED = 20260923


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()


def _load(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return (json.load(f) if path.endswith(".json") else yaml.safe_load(f)) or {}


# ------------------------------------------------------------------ inputs

def load_cases(path: str) -> dict:
    doc = _load(path)
    contracts.validate(doc, "vygl.eval-cases/1")
    ids = [c["id"] for c in doc["cases"]]
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        raise contracts.ContractError(f"duplicate case ids: {dup[:5]}")
    return doc


def check_cases(doc: dict, root: str) -> list[str]:
    """Protocol constraints beyond the schema (PROTOCOL.md section 2).

    Held-out sets must be project-disjoint from the development corpus, use full trees,
    and be adjudicated by humans before any arm runs on them.
    """
    issues = []
    for c in doc["cases"]:
        loc = c["locator"]
        if os.path.isabs(loc["path"]) or loc["path"].startswith(".."):
            issues.append(f"{c['id']}: locator path must be relative to the tree")
    if doc["purpose"] != "held-out":
        return issues
    from . import cve
    dev = {e["repo"].rstrip("/").removesuffix(".git").lower()
           for e in cve.load_groundtruth(cve.default_groundtruth(root)) if e.get("repo")}
    for c in doc["cases"]:
        repo = (c["source"].get("repo") or "").rstrip("/").removesuffix(".git").lower()
        if repo in dev:
            issues.append(f"{c['id']}: {repo} is in the development corpus")
        if c["source"]["tree_kind"] != "full":
            issues.append(f"{c['id']}: held-out cases need full trees")
        if c["adjudication"]["kind"] != "human":
            issues.append(f"{c['id']}: held-out cases need human adjudication")
        if c["truth"]["expected_verdict"] is None:
            issues.append(f"{c['id']}: not adjudicated for resolvability")
    return issues


def load_config(path: str) -> dict:
    doc = _load(path)
    contracts.validate(doc, "vygl.eval-config/1")
    if any(ARMS[a]["model"] for a in doc["arms"]) and doc["provider"]["kind"] == "none":
        raise contracts.ContractError("model arms " + ", ".join(
            a for a in doc["arms"] if ARMS[a]["model"]) + " need a provider")
    return doc


def tree_name(repo: str, commit: str) -> str:
    """Neutral directory name for a materialised tree (no CVE id, no project name)."""
    return "t-" + digest(f"{repo}@{commit}")[:16]


def resolve_tree(case: dict, root: str, trees_dir: str | None) -> tuple[str | None, str]:
    """(directory, kind actually used). A full materialised tree wins over a sparse one."""
    src = case["source"]
    if trees_dir and src.get("repo") and src.get("commit"):
        p = os.path.join(trees_dir, tree_name(src["repo"], src["commit"]))
        if os.path.isdir(p):
            return p, "full"
    t = src.get("tree")
    if t:
        p = t if os.path.isabs(t) else os.path.join(root, t)
        if os.path.isdir(p):
            return p, src["tree_kind"]
    return None, "missing"


def materialize(case: dict, trees_dir: str, timeout: int = 900) -> tuple[bool, str]:
    """Shallow full checkout of the case commit into ``trees_dir`` (network).

    Only git runs: no hooks (none are cloned, and hooksPath is nulled), no submodules,
    no LFS smudge, no project code.
    """
    src = case["source"]
    if not (src.get("repo") and src.get("commit")):
        return False, "case has no repository/commit"
    dest = os.path.join(trees_dir, tree_name(src["repo"], src["commit"]))
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1"}
    git = ["git", "-c", "core.hooksPath=/dev/null", "-c", "protocol.file.allow=never"]

    def sh(args, t=timeout):
        return subprocess.run(git + ["-C", dest] + args, capture_output=True, text=True,
                              timeout=t, env=env)
    if os.path.isdir(os.path.join(dest, ".git")):
        head = sh(["rev-parse", "HEAD"], 60)
        if head.returncode == 0 and head.stdout.strip() == src["commit"]:
            return True, "cached"
    os.makedirs(dest, exist_ok=True)
    for args in (["init", "-q"], ["remote", "add", "origin", src["repo"]]):
        sh(args, 60)
    r = sh(["fetch", "-q", "--depth", "1", "origin", src["commit"]])
    if r.returncode != 0:
        return False, "fetch: " + r.stderr.strip()[-300:]
    r = sh(["checkout", "-q", "FETCH_HEAD"])
    if r.returncode != 0:
        return False, "checkout: " + r.stderr.strip()[-300:]
    return True, "fetched"


# ------------------------------------------------------------------ providers

class Guard(Provider):
    """Apply the output-token budget and refuse requests carrying case metadata."""

    def __init__(self, inner: Provider, max_tokens: int):
        self.inner, self.max_tokens = inner, max_tokens
        self.name, self.remote = inner.name, inner.remote
        self.forbidden: list[tuple[str, str]] = []

    def identity(self) -> dict:
        return self.inner.identity()

    def complete(self, req: ModelRequest) -> ModelResponse:
        req.max_tokens = self.max_tokens
        text = req.system + "\n" + req.user
        for label, value in self.forbidden:
            if value and value in text:
                raise ProviderError("configuration", f"request contains the {label}; refused")
        return self.inner.complete(req)


def provider_kind(p: Provider | None) -> str:
    if p is None:
        return "none"
    ident = p.identity()
    return {"authored": "authored", "replay": "replay", "scripted": "scripted"}.get(
        ident.get("provider"), ident.get("provider") or "unknown")


# ------------------------------------------------------------------ preparation

def prepare(case: dict, root: str, kb: KnowledgeBase, engine: str, strategies: list[str],
            budget: dict, trees_dir: str | None, scan_cache: str | None) -> dict:
    """Reproduce the case's finding and collect the evidence each strategy needs."""
    loc = case["locator"]
    out = {"case": case["id"], "tree": None, "tree_used": None, "error": None,
           "finding": None, "bundles": {}, "scan_complete": None, "scan_problems": [],
           "has_spec": kb.spec_for_rule(loc["rule"]) is not None}
    tree, kind = resolve_tree(case, root, trees_dir)
    out["tree"], out["tree_used"] = tree, kind
    if tree is None:
        out["error"] = "tree-missing"
        return out
    try:
        sel = runner.select(root, kb, rule_ids=[loc["rule"]])
        res = runner.scan(root, tree, kb, sel, engine_name=engine, cache_dir=scan_cache,
                          paths=[loc["path"]])
    except (ValueError, FileNotFoundError, OSError) as e:
        out["error"] = "scan-failed"
        out["scan_problems"] = [str(e)[:300]]
        return out
    out["scan_complete"], out["scan_problems"] = res["complete"], res["scan_problems"]
    hits = [f for f in res["findings"] if f["rule"]["id"] == loc["rule"]
            and f["location"]["path"] == loc["path"] and f["location"]["start"] == loc["line"]]
    if not hits:
        out["error"] = "finding-not-reproduced" if res["complete"] else "scan-incomplete"
        return out
    f = sorted(hits, key=lambda x: (x["location"].get("start_col", 0), x["id"]))[0]
    out["finding"] = f
    b = Budget(max_files=budget["max_files"], max_bytes=budget["max_bytes"],
               max_item_lines=budget["max_item_lines"])
    for s in strategies:
        out["bundles"][s] = runner.evidence_for({**res, "findings": [f]}, kb, s, [f["id"]],
                                                b)[f["id"]]
    return out


def _mentions(bundle: dict, case: dict) -> bool:
    """Does repository content quoted in the evidence name the case's CVE or commits?"""
    vals = [v for v in (case.get("refs") or {}).values() if v and len(v) >= 7]
    return any(v in it["text"] for it in bundle["items"] for v in vals)


def _outcome(case: dict, arm: str, rep: int, prep: dict, a: dict | None,
             err: str | None = None) -> dict:
    o = {"case": case["id"], "arm": arm, "repeat": rep, "project": case["project"],
         "rule": case["locator"]["rule"], "has_spec": prep["has_spec"],
         "tree_used": prep["tree_used"], "scan_complete": prep["scan_complete"]}
    if a is None:
        o.update({"status": "operational", "error": err, "verdict": None, "lean": "none"})
        return o
    b = prep["bundles"][ARMS[arm]["strategy"]]
    reqs = b["requests"]
    o.update({
        "status": a["status"], "error": (a.get("error") or {}).get("kind"),
        "verdict": a["verdict"], "lean": a["lean"],
        "conditions": {c["ref"]: [c["status"], c["basis"]] for c in a["conditions"]},
        "credited_mitigations": sorted(m["ref"] for m in a.get("mitigations", [])
                                       if m.get("effective") is True),
        "normalization": [n["code"] for n in a["normalization"]],
        "model_confidence": a.get("model_confidence"),
        "evidence": {"strategy": b["strategy"], "items": len(b["items"]),
                     "files_read": b["scope"]["files_read"],
                     "bytes_read": b["scope"]["bytes_read"],
                     "requests": len(reqs),
                     "found": sum(1 for r in reqs if r["status"] == "found"),
                     "truncated": sum(1 for r in reqs if r["status"] == "truncated"),
                     "digest": b["digest"]},
        "evidence_mentions_refs": _mentions(b, case),
        "usage": a.get("usage") or {},
        "assessment": a["identity"]["digest"]})
    return o


# ------------------------------------------------------------------ run

def run(config_path: str, root: str, out_dir: str, provider: Provider | None = None,
        trees_dir: str | None = None, scan_cache: str | None = None,
        only: list[str] | None = None, log=None) -> dict:
    """Execute a frozen configuration. ``provider`` is built by the caller from the
    config (see benchmark/eval_investigation.py); None means no model."""
    cfg = load_config(config_path)
    cases_path = os.path.join(root, cfg["cases"])
    cases_doc = load_cases(cases_path)
    issues = check_cases(cases_doc, root)
    if issues:
        raise contracts.ContractError("case set violates the protocol: " + "; ".join(issues[:5]))
    cases = [c for c in cases_doc["cases"] if not only or c["id"] in only]
    kb = KnowledgeBase.load(root)
    arms = list(cfg["arms"])
    if any(ARMS[a]["model"] for a in arms) and provider is None:
        raise ValueError("this configuration has model arms but no provider was given")
    guard = Guard(provider, cfg["budget"]["max_output_tokens"]) if provider else None
    strategies = sorted({ARMS[a]["strategy"] for a in arms})
    os.makedirs(out_dir, exist_ok=True)
    eng = E.identify_engine(cfg["engine"])
    rules = sorted({c["locator"]["rule"] for c in cases})
    rule_files = {}
    for rid in rules:
        try:
            p = runner.select(root, kb, rule_ids=[rid]).rule_paths[0]
            rule_files[rid] = {"path": p, "sha256": sha256_file(os.path.join(root, p))}
        except ValueError:
            rule_files[rid] = None
    kdig, kn = files_digest(os.path.join(root, "knowledge"))
    record = {
        "schema": "vygl.eval-run/1", "runner": RUNNER_VERSION, "vygl_rules": __version__,
        "created": _now(), "finished": None,
        "protocol": {"path": PROTOCOL, "git_blob": _blob(os.path.join(root, PROTOCOL))},
        "config": {"path": os.path.relpath(config_path, root), "git_blob": _blob(config_path),
                   **cfg},
        "cases": {"path": cfg["cases"], "git_blob": _blob(cases_path), "id": cases_doc["id"],
                  "purpose": cases_doc["purpose"], "assigned": len(cases),
                  "subset": sorted(only) if only else None},
        "engine": {**eng.as_dict(), "taint_intrafile": eng.is_opengrep},
        "knowledge": {"digest": kdig, "files": kn}, "rules": rule_files,
        "prompts": {p: load_prompt(p)[2] for p in sorted({ARMS[a]["prompt"] for a in arms
                                                          if ARMS[a]["prompt"]})},
        "provider": provider.identity() if provider else None,
        "provider_kind": provider_kind(provider),
        "arms": {a: ARMS[a] for a in arms}, "trees_dir": bool(trees_dir),
    }
    with open(os.path.join(out_dir, "cases.json"), "w", encoding="utf-8") as f:
        json.dump({**cases_doc, "cases": cases}, f, indent=1)
    outcomes, calls = [], 0
    asm_f = gzip.open(os.path.join(out_dir, "assessments.jsonl.gz"), "wt", encoding="utf-8")
    ev_f = gzip.open(os.path.join(out_dir, "evidence.jsonl.gz"), "wt", encoding="utf-8")
    try:
        for i, case in enumerate(cases, 1):
            prep = prepare(case, root, kb, cfg["engine"], strategies, cfg["budget"],
                           trees_dir, scan_cache)
            if log:
                log(f"[{i}/{len(cases)}] {case['id']} {case['locator']['rule']} "
                    f"{prep['error'] or 'reproduced'}")
            for s, b in prep["bundles"].items():
                ev_f.write(json.dumps({"case": case["id"], "strategy": s, "bundle": {
                    **b, "scope": {k: v for k, v in b["scope"].items() if k != "root"}}}) + "\n")
            if guard:
                guard.forbidden = [("case id", case["id"]),
                                   ("tree path", os.path.realpath(prep["tree"] or "") or None)]
            for arm in arms:
                spec = ARMS[arm]
                reps = cfg["repeats"] if spec["model"] else 1
                for r in range(1, reps + 1):
                    if prep["error"]:
                        outcomes.append(_outcome(case, arm, r, prep, None, prep["error"]))
                        continue
                    a = assess(prep["finding"], prep["bundles"][spec["strategy"]], kb,
                               guard if spec["model"] else None,
                               spec["prompt"] or "structured.v1")
                    calls += 1 if spec["model"] else 0
                    asm_f.write(json.dumps({"case": case["id"], "arm": arm, "repeat": r,
                                            "assessment": a}) + "\n")
                    outcomes.append(_outcome(case, arm, r, prep, a))
    finally:
        asm_f.close()
        ev_f.close()
    with open(os.path.join(out_dir, "outcomes.jsonl"), "w", encoding="utf-8") as f:
        for o in outcomes:
            f.write(json.dumps(o, sort_keys=True) + "\n")
    record["finished"] = _now()
    record["model_calls"] = calls
    record["operational_failures"] = dict(collections.Counter(
        o["error"] for o in outcomes if o["status"] == "operational" and o["repeat"] == 1
        and o["arm"] == arms[0]))
    with open(os.path.join(out_dir, "run.json"), "w", encoding="utf-8") as f:
        json.dump(record, f, indent=1)
    return record


def _blob(path: str) -> str | None:
    if not os.path.isfile(path):
        return None
    with open(path, "rb") as f:
        return git_blob_id(f.read())


# ------------------------------------------------------------------ estimate

def estimate(config_path: str, root: str, trees_dir: str | None = None,
             scan_cache: str | None = None, model: str | None = None,
             chars_per_token: tuple[float, float] = (4.0, 3.0),
             output_tokens: tuple[int, int] | None = None) -> dict:
    """Resource estimate for a live run, computed offline from the real requests.

    Every case is prepared exactly as in a run and each model arm's request is
    rendered, so input sizes are measured, not guessed. Tokens are estimated from
    characters within a stated range; output is bounded by an assumed typical size
    and by the configured maximum.
    """
    cfg = load_config(config_path)
    cases = load_cases(os.path.join(root, cfg["cases"]))["cases"]
    kb = KnowledgeBase.load(root)
    arms = [a for a in cfg["arms"] if ARMS[a]["model"]]
    strategies = sorted({ARMS[a]["strategy"] for a in arms})
    model = model or cfg["provider"].get("model")
    out_lo, out_hi = output_tokens or (1500, cfg["budget"]["max_output_tokens"])
    per_arm = {a: {"requests": 0, "chars": 0} for a in arms}
    failures = collections.Counter()
    for case in cases:
        prep = prepare(case, root, kb, cfg["engine"], strategies, cfg["budget"], trees_dir,
                       scan_cache)
        if prep["error"]:
            failures[prep["error"]] += 1
            continue
        for a in arms:
            b = prep["bundles"][ARMS[a]["strategy"]]
            req = render_prompt(ARMS[a]["prompt"], prep["finding"], b, kb,
                                base_conditions(prep["finding"], b, kb))
            per_arm[a]["requests"] += 1
            per_arm[a]["chars"] += len(req.system) + len(req.user) + len(
                json.dumps(req.schema or {}))
    reps = cfg["repeats"]
    calls = sum(v["requests"] for v in per_arm.values()) * reps
    chars = sum(v["chars"] for v in per_arm.values()) * reps
    tin = (round(chars / chars_per_token[0]), round(chars / chars_per_token[1]))
    tout = (calls * out_lo, calls * out_hi)
    price = PRICES.get(model or "")
    cost = None
    if price:
        cost = (round(tin[0] * price[0] / 1e6 + tout[0] * price[1] / 1e6, 2),
                round(tin[1] * price[0] / 1e6 + tout[1] * price[1] / 1e6, 2))
    return {"config": os.path.relpath(config_path, root), "model": model,
            "cases": len(cases), "operational_failures": dict(failures),
            "arms": arms, "repeats": reps, "model_calls": calls,
            "per_arm": per_arm, "input_chars": chars,
            "input_tokens_range": tin, "output_tokens_range": tout,
            "assumptions": {"chars_per_token": chars_per_token,
                            "output_tokens_per_call": [out_lo, out_hi],
                            "price_usd_per_mtok": price,
                            "note": "output upper bound is the configured maximum per call; "
                                    "thinking tokens count as output"},
            "cost_usd_range": cost}


# ------------------------------------------------------------------ statistics

def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float] | None:
    if n == 0:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(max(0.0, c - h), 4), round(min(1.0, c + h), 4))


def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact McNemar p-value for discordant counts b and c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def holm(pvals: dict[str, float]) -> dict[str, float]:
    order = sorted(pvals, key=lambda k: pvals[k])
    m, out, running = len(order), {}, 0.0
    for i, k in enumerate(order):
        running = max(running, min(1.0, (m - i) * pvals[k]))
        out[k] = round(running, 6)
    return out


def cluster_bootstrap(rows: list[tuple[str, float, float]], n: int = BOOTSTRAP,
                      seed: int = SEED) -> tuple[float, float] | None:
    """95% percentile CI of mean(a) - mean(b), resampling projects with replacement."""
    by = collections.defaultdict(list)
    for proj, a, b in rows:
        by[proj].append((a, b))
    projects = sorted(by)
    if len(projects) < 2:
        return None
    rng = random.Random(seed)
    stats = []
    for _ in range(n):
        sa = sb = cnt = 0
        for _p in range(len(projects)):
            for a, b in by[projects[rng.randrange(len(projects))]]:
                sa, sb, cnt = sa + a, sb + b, cnt + 1
        stats.append((sa - sb) / cnt)
    stats.sort()
    return (round(stats[int(0.025 * n)], 4), round(stats[min(n - 1, int(0.975 * n))], 4))


def required_n(delta: float, psi: float = PLANNING_PSI, za: float = 1.959964,
               zb: float = 0.841621) -> float:
    """Paired (McNemar) sample size for a difference ``delta`` with discordance ``psi``."""
    return (za * math.sqrt(psi) + zb * math.sqrt(psi - delta * delta)) ** 2 / delta ** 2


def mde(n: int, psi: float = PLANNING_PSI) -> float | None:
    """Smallest difference detectable with power 0.8 at alpha 0.05 for ``n`` pairs."""
    if n <= 0:
        return None
    lo, hi = 1e-4, math.sqrt(psi) - 1e-9
    if required_n(hi, psi) > n:
        return None
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if required_n(mid, psi) > n else (lo, mid)
    return round(hi, 4)


# ------------------------------------------------------------------ scoring

def _majority(reps: list[dict]) -> str:
    labels = [o["verdict"] if o["status"] == "completed" else "error" for o in reps]
    top, k = collections.Counter(labels).most_common(1)[0]
    return top if k * 2 > len(labels) else "no-majority"


def case_results(cases: list[dict], outcomes: list[dict], arms: list[str]) -> dict:
    by = collections.defaultdict(list)
    for o in outcomes:
        by[(o["case"], o["arm"])].append(o)
    out = {}
    for c in cases:
        t = c["truth"]
        for arm in arms:
            reps = sorted(by.get((c["id"], arm), []), key=lambda o: o["repeat"])
            if not reps:
                continue
            v = _majority(reps)
            adjudicated = t["expected_verdict"] is not None
            out[(c["id"], arm)] = {
                "case": c["id"], "arm": arm, "project": c["project"], "verdict": v,
                "repeats": [o["verdict"] if o["status"] == "completed" else
                            f"error:{o['error']}" for o in reps],
                "truth": t["status"], "expected": t["expected_verdict"],
                "resolvable": t["resolvable"],
                "correct": (v == t["expected_verdict"]) if adjudicated else None,
                "wrong_dismissal": t["status"] == "vulnerable" and v in DISMISSALS,
                "unsupported_vulnerable": t["status"] != "vulnerable" and v == "vulnerable",
                "completed": v in VERDICTS,
                "operational": all(o["status"] == "operational" for o in reps),
            }
    return out


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 3) if xs else None


def arm_summary(arm: str, res: list[dict], outs: list[dict]) -> dict:
    n = len(res)
    adj = [r for r in res if r["correct"] is not None]
    k = sum(1 for r in adj if r["correct"])
    vul = [r for r in res if r["truth"] == "vulnerable"]
    neg = [r for r in res if r["truth"] != "vulnerable"]
    wd = sum(1 for r in res if r["wrong_dismissal"])
    uv = sum(1 for r in res if r["unsupported_vulnerable"])
    by_truth = {t: dict(collections.Counter(r["verdict"] for r in res if r["truth"] == t))
                for t in ("vulnerable", "not_vulnerable", "not_applicable")
                if any(r["truth"] == t for r in res)}
    done = [o for o in outs if o["status"] == "completed"]
    usage = [o.get("usage") or {} for o in done]
    cost = [u.get("cost_usd") for u in usage if u.get("cost_usd") is not None]
    return {
        "arm": arm, "label": ARMS[arm]["label"], "cases": n,
        "primary": {"adjudicated": len(adj), "correct": k,
                    "rate": round(k / len(adj), 4) if adj else None,
                    "ci95": wilson(k, len(adj)),
                    "incomplete": sum(1 for r in adj if r["resolvable"] and
                                      r["verdict"] == "unresolved"),
                    "correct_abstentions": sum(1 for r in adj if r["resolvable"] is False and
                                               r["verdict"] == "unresolved")},
        "wrong_dismissals": {"count": wd, "of_vulnerable": len(vul),
                             "rate": round(wd / len(vul), 4) if vul else None,
                             "ci95": wilson(wd, len(vul))},
        "unsupported_vulnerable": {"count": uv, "of_negative": len(neg),
                                   "rate": round(uv / len(neg), 4) if neg else None,
                                   "ci95": wilson(uv, len(neg))},
        "completion": {"completed": sum(1 for r in res if r["completed"]), "cases": n,
                       "operational": sum(1 for r in res if r["operational"]),
                       "no_majority": sum(1 for r in res if r["verdict"] == "no-majority"),
                       "errors": dict(collections.Counter(o["error"] for o in outs
                                                          if o["status"] != "completed"))},
        "verdicts_by_truth": by_truth,
        "normalization": dict(sorted(collections.Counter(
            code for o in done for code in o.get("normalization", [])).items())),
        "costs": {"calls": len([o for o in outs if o["status"] != "operational"]),
                  "files_read_mean": _mean([(o.get("evidence") or {}).get("files_read") for o in done]),
                  "bytes_read_mean": _mean([(o.get("evidence") or {}).get("bytes_read") for o in done]),
                  "evidence_items_mean": _mean([(o.get("evidence") or {}).get("items") for o in done]),
                  "input_tokens": sum(u.get("input_tokens", 0) for u in usage),
                  "output_tokens": sum(u.get("output_tokens", 0) for u in usage),
                  "latency_ms_mean": _mean([u.get("latency_ms") for u in usage]),
                  "cost_usd": round(sum(cost), 4) if cost else None,
                  "cost_per_correct_usd": round(sum(cost) / k, 4) if cost and k else None},
        "evidence_mentions_refs": sum(1 for o in done if o.get("evidence_mentions_refs")),
    }


def compare(q: str, a: str, b: str, what: str, results: dict, cases: list[dict]) -> dict:
    ids = [c["id"] for c in cases if (c["id"], a) in results and (c["id"], b) in results]
    ra = [results[(i, a)] for i in ids]
    rb = [results[(i, b)] for i in ids]
    adj = [(x, y) for x, y in zip(ra, rb) if x["correct"] is not None]
    out = {"question": q, "a": a, "b": b, "what": what, "paired_cases": len(ids),
           "adjudicated_pairs": len(adj),
           "projects": len({x["project"] for x, _ in adj}),
           "agreement_on_verdict": round(sum(1 for x, y in zip(ra, rb)
                                             if x["verdict"] == y["verdict"]) / len(ids), 4)
           if ids else None}
    wd_rows = [(x["project"], float(x["wrong_dismissal"]), float(y["wrong_dismissal"]))
               for x, y in zip(ra, rb)]
    wd_a, wd_b = sum(r[1] for r in wd_rows), sum(r[2] for r in wd_rows)
    out["wrong_dismissal"] = {"a": int(wd_a), "b": int(wd_b),
                              "diff": round((wd_a - wd_b) / len(ids), 4) if ids else None,
                              "ci95": cluster_bootstrap(wd_rows)}
    if not adj:
        out.update({"decision": "not evaluable: no adjudicated cases", "p": None})
        return out
    b01 = sum(1 for x, y in adj if x["correct"] and not y["correct"])
    b10 = sum(1 for x, y in adj if y["correct"] and not x["correct"])
    rows = [(x["project"], float(x["correct"]), float(y["correct"])) for x, y in adj]
    diff = (sum(r[1] for r in rows) - sum(r[2] for r in rows)) / len(rows)
    out.update({"a_correct": int(sum(r[1] for r in rows)), "b_correct": int(sum(r[2] for r in rows)),
                "discordant": {"a_only": b01, "b_only": b10},
                "diff": round(diff, 4), "ci95": cluster_bootstrap(rows),
                "p": round(mcnemar_exact(b01, b10), 6),
                "mde": mde(len(adj))})
    return out


def decide(c: dict) -> str:
    """Decision rule of PROTOCOL.md section 6 (uses the Holm-adjusted p)."""
    if c.get("p") is None:
        return c.get("decision", "not evaluable")
    ci, wd = c.get("ci95"), c["wrong_dismissal"]
    wd_hi = wd["ci95"][1] if wd.get("ci95") else None
    if ci is None or wd_hi is None:
        return "inconclusive: fewer than two projects, no cluster interval"
    if c["diff"] >= SMALLEST_USEFUL and c["p_holm"] < 0.05 and wd_hi <= WD_MARGIN:
        return "better"
    if wd["b"] and wd["a"] <= 0.5 * wd["b"] and ci[0] >= -WD_MARGIN and \
            wd["ci95"][1] < 0:
        return "better (fewer wrong dismissals, no loss in correctness)"
    if ci[1] < SMALLEST_USEFUL:
        return "no useful improvement"
    return "inconclusive"


def not_a_measurement(record: dict) -> str | None:
    """Why a run's comparisons must not be read as findings (None if they may)."""
    why = []
    if record["cases"]["purpose"] == "demonstration":
        why.append("demonstration cases")
    if record["provider_kind"] in ("authored", "scripted"):
        why.append(f"{record['provider_kind']} responses, no model")
    if record["cases"].get("subset"):
        why.append("a subset of the case set")
    return "; ".join(why) or None


def score(run_dir: str) -> dict:
    with open(os.path.join(run_dir, "run.json"), encoding="utf-8") as f:
        record = json.load(f)
    with open(os.path.join(run_dir, "cases.json"), encoding="utf-8") as f:
        cases = json.load(f)["cases"]
    with open(os.path.join(run_dir, "outcomes.jsonl"), encoding="utf-8") as f:
        outcomes = [json.loads(line) for line in f if line.strip()]
    arms = list(record["arms"])
    results = case_results(cases, outcomes, arms)
    summary = {"run": {k: record[k] for k in ("created", "runner", "vygl_rules",
                                               "provider", "provider_kind")},
               "protocol": record["protocol"], "cases": record["cases"],
               "config": record["config"]["id"], "engine": record["engine"]["version"],
               "arms": {}, "comparisons": [], "case_results": []}
    for arm in arms:
        res = [r for (cid, a), r in results.items() if a == arm]
        summary["arms"][arm] = arm_summary(arm, res, [o for o in outcomes if o["arm"] == arm])
    comps = [compare(q, a, b, w, results, cases) for q, a, b, w in COMPARISONS
             if a in arms and b in arms]
    adj = holm({c["question"]: c["p"] for c in comps if c.get("p") is not None})
    caveat = not_a_measurement(record)
    for c in comps:
        c["p_holm"] = adj.get(c["question"])
        c["rule_output"] = decide(c)
        c["decision"] = f"none: {caveat}" if caveat else (
            f"exploratory: {c['rule_output']}" if record["cases"]["purpose"] == "development"
            else c["rule_output"])
    summary["comparisons"] = comps
    summary["case_results"] = sorted(results.values(), key=lambda r: (r["case"], r["arm"]))
    summary["cases_overview"] = {
        "assigned": len(cases),
        "adjudicated": sum(1 for c in cases if c["truth"]["expected_verdict"] is not None),
        "by_truth": dict(collections.Counter(c["truth"]["status"] for c in cases)),
        "by_adjudication": dict(collections.Counter(c["adjudication"]["kind"] for c in cases)),
        "projects": len({c["project"] for c in cases}),
        "mde_at_adjudicated_n": mde(sum(1 for c in cases
                                        if c["truth"]["expected_verdict"] is not None)),
        "tree_used": dict(collections.Counter(
            o["tree_used"] for o in outcomes if o["arm"] == arms[0] and o["repeat"] == 1)),
        "has_spec": sum(1 for c in cases if any(o["has_spec"] for o in outcomes
                                                  if o["case"] == c["id"])),
    }
    with open(os.path.join(run_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1)
    with open(os.path.join(run_dir, "report.md"), "w", encoding="utf-8") as f:
        f.write(render_report(summary, record))
    return summary


# ------------------------------------------------------------------ report

def _pct(x):
    return "n/a" if x is None else f"{100 * x:.1f}%"


def _n(x):
    if x is None:
        return "-"
    return f"{x:,.0f}" if isinstance(x, (int, float)) and abs(x) >= 100 else str(x)


def _ci(ci):
    return "" if not ci else f" [{100 * ci[0]:.1f}, {100 * ci[1]:.1f}]"


def banner(record: dict) -> list[str]:
    kind, purpose = record["provider_kind"], record["cases"]["purpose"]
    out = []
    if purpose == "demonstration":
        out.append("> **Demonstration cases.** The authors chose every outcome; these numbers "
                   "check plumbing and normalisation and are not evaluation evidence.")
    elif purpose == "development":
        out.append("> **Development cases.** This corpus shaped the rules and labels are "
                   "derived, not adjudicated; results are exploratory.")
    if kind in ("authored", "scripted"):
        out.append(f"> **No model was evaluated.** The `{kind}` provider returns hand-written "
                   "or scripted responses.")
    elif kind == "replay":
        out.append("> Replayed recording of provider "
                   f"`{(record['provider'] or {}).get('recorded_from')}`: responses were not "
                   "regenerated.")
    elif kind == "none":
        out.append("> No model arm: only the deterministic assessor ran.")
    return out


def render_report(s: dict, record: dict) -> str:
    L = [f"# Investigation evaluation: `{s['config']}`", ""] + banner(record) + [""]
    ov = s["cases_overview"]
    prov = s["run"]["provider"] or {}
    L += ["## Run", "",
          f"- created {s['run']['created']}; runner `{s['run']['runner']}`; vygl-rules "
          f"{s['run']['vygl_rules']}; engine {s['engine']}",
          f"- protocol `{s['protocol']['path']}` blob `{(s['protocol']['git_blob'] or '')[:12]}`"
          f"; config blob `{(record['config']['git_blob'] or '')[:12]}`",
          f"- cases `{s['cases']['id']}` ({s['cases']['purpose']}), {ov['assigned']} assigned, "
          f"{ov['adjudicated']} adjudicated, {ov['projects']} projects; truth "
          + ", ".join(f"{k} {v}" for k, v in sorted(ov["by_truth"].items()))
          + "; labels " + ", ".join(f"{k} {v}" for k, v in sorted(ov["by_adjudication"].items())),
          f"- trees used: " + ", ".join(f"{k} {v}" for k, v in sorted(ov["tree_used"].items()))
          + f"; cases whose rule has a specification: {ov['has_spec']}",
          f"- provider: {s['run']['provider_kind']}"
          + (f" (`{prov.get('model')}`)" if prov.get("model") else "")
          + f"; repeats {record['config']['repeats']}; budget "
          + ", ".join(f"{k}={v}" for k, v in record["config"]["budget"].items()),
          ""]
    L += ["## Primary outcome: correct investigations (adjudicated cases)", ""]
    if not ov["adjudicated"]:
        L += ["No case in this set is adjudicated for resolvability, so the primary outcome "
              "is not defined (PROTOCOL.md section 3). Secondary outcomes follow.", ""]
    else:
        L += ["| arm | | correct / adjudicated | rate [95% CI] | incomplete | correct abstentions |",
              "|---|---|---|---|---|---|"]
        for a, x in s["arms"].items():
            p = x["primary"]
            L.append(f"| {a} | {x['label']} | {p['correct']} / {p['adjudicated']} | "
                     f"{_pct(p['rate'])}{_ci(p['ci95'])} | {p['incomplete']} | "
                     f"{p['correct_abstentions']} |")
        L += ["", f"Minimum detectable paired difference at this n (power 0.8, planning "
              f"discordance {PLANNING_PSI}): {_pct(ov['mde_at_adjudicated_n'])}.", ""]
    L += ["## Secondary outcomes (every assigned case)", "",
          "| arm | completed | wrong dismissals [95% CI] | unsupported 'vulnerable' [95% CI] "
          "| no majority | operational |", "|---|---|---|---|---|---|"]
    for a, x in s["arms"].items():
        c, wd, uv = x["completion"], x["wrong_dismissals"], x["unsupported_vulnerable"]
        L.append(f"| {a} | {c['completed']} / {c['cases']} | {wd['count']} / "
                 f"{wd['of_vulnerable']} {_pct(wd['rate'])}{_ci(wd['ci95'])} | {uv['count']} / "
                 f"{uv['of_negative']} {_pct(uv['rate'])}{_ci(uv['ci95'])} | "
                 f"{c['no_majority']} | {c['operational']} |")
    L += ["", "### Verdicts by truth status", "", "| arm | truth | " + " | ".join(
        VERDICTS + ("error", "no-majority")) + " |", "|---" * (len(VERDICTS) + 4) + "|"]
    for a, x in s["arms"].items():
        for t, cnt in x["verdicts_by_truth"].items():
            L.append(f"| {a} | {t} | " + " | ".join(str(cnt.get(v, 0)) for v in
                                                    VERDICTS + ("error", "no-majority")) + " |")
    L += ["", "### Normalisation adjustments and errors", ""]
    for a, x in s["arms"].items():
        L.append(f"- {a}: " + (", ".join(f"{k} {v}" for k, v in x["normalization"].items())
                               or "none") + "; errors: " + (", ".join(
                                   f"{k} {v}" for k, v in x["completion"]["errors"].items())
                                   or "none")
                 + (f"; evidence quoting the CVE id or commits: {x['evidence_mentions_refs']}"
                    if x["evidence_mentions_refs"] else ""))
    L += ["", "### Costs", "", "| arm | calls | files read (mean) | bytes read (mean) | "
          "evidence items (mean) | input tok | output tok | latency ms (mean) | USD | "
          "USD / correct |", "|---|---|---|---|---|---|---|---|---|---|"]
    for a, x in s["arms"].items():
        k = x["costs"]
        L.append(f"| {a} | {k['calls']} | {_n(k['files_read_mean'])} | "
                 f"{_n(k['bytes_read_mean'])} | {_n(k['evidence_items_mean'])} | "
                 f"{_n(k['input_tokens'])} | {_n(k['output_tokens'])} | "
                 f"{_n(k['latency_ms_mean'])} | {_n(k['cost_usd'])} | "
                 f"{_n(k['cost_per_correct_usd'])} |")
    if s["comparisons"]:
        L += ["", "## Paired comparisons", "",
              "| Q | comparison | pairs (adjudicated) | diff in correct [95% cluster CI] | "
              "McNemar p (Holm) | diff in wrong dismissals [95% CI] | verdict agreement | "
              "decision |", "|---|---|---|---|---|---|---|---|"]
        for c in s["comparisons"]:
            wd = c["wrong_dismissal"]
            L.append(f"| {c['question']} | {c['a']} vs {c['b']}: {c['what']} | "
                     f"{c['paired_cases']} ({c['adjudicated_pairs']}) | "
                     f"{_pct(c.get('diff'))}{_ci(c.get('ci95'))} | "
                     f"{c.get('p')} ({c.get('p_holm')}) | {_pct(wd['diff'])}{_ci(wd['ci95'])} | "
                     f"{_pct(c['agreement_on_verdict'])} | {c['decision']} |")
    L += ["", "## Per-case outcomes", "", "| case | arm | truth | expected | verdict | repeats |",
          "|---|---|---|---|---|---|"]
    for r in s["case_results"]:
        mark = "" if r["correct"] is None else (" ✓" if r["correct"] else " ✗")
        flag = " (wrong dismissal)" if r["wrong_dismissal"] else (
            " (unsupported vulnerable)" if r["unsupported_vulnerable"] else "")
        L.append(f"| {r['case']} | {r['arm']} | {r['truth']} | {r['expected'] or '-'} | "
                 f"{r['verdict']}{mark}{flag} | {', '.join(r['repeats'])} |")
    L += ["", "Scoring: `vygl_rules/eval/investigation.py`; decision rules and margins: "
          "PROTOCOL.md section 6. A demonstration, development, or offline-provider run is "
          "never evidence that automatic suppression is safe.", ""]
    return "\n".join(L)
