#!/usr/bin/env python3
"""Rank vygl rules by NOISE — how loudly each fires on real, mostly-benign code.

The published recall benchmarks (docs/BENCHMARKS.md) scan *deliberately-vulnerable*
corpora. This is the opposite axis: scan the production engine + ruleset over real,
popular, mostly-benign open-source projects where genuine vulnerabilities are rare
relative to code volume — so **finding-volume ≈ a false-positive proxy**. The point is
to surface the *outlier* rules whose noise is so extreme they'd overwhelm even the
downstream LLM verifier and erode trust (alert fatigue) once the rules ship.

Deterministic, reproducible, LLM-free. Each firing rule gets empirical volume metrics
(findings, density per KLOC, project breadth, file concentration) joined with static
rule signals (confidence, taint vs pattern, missing pattern-not, severity, broad regex)
into a composite production-noise-risk score. Emits benchmark/noise_report.{json,md}.

Engine = the production parity command (`opengrep scan --taint-intrafile --no-strict`,
see `make parity`). Resolve order: --engine, $VYGL_NOISE_SEMGREP, opengrep, semgrep.

    python benchmark/noise.py --print-fetch | sh      # clone corpora into vendor/noise/
    python benchmark/noise.py                          # scan + score (all 5 langs)
    python benchmark/noise.py --langs python --from-cache   # re-score without rescanning
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import os
import re
import shutil
import subprocess
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "ingest"))
from ingest import CWE_CATEGORY, cwe_ids  # noqa: E402

RULES = os.path.join(REPO, "rules")
NOISE_VENDOR = os.path.join(REPO, "vendor", "noise")
CACHE_DIR = os.path.join(REPO, "benchmark", "corpora", "noise")

# ---- corpus catalogue (single source of truth; also drives --print-fetch) ----
# Mostly-benign real code: mature libraries (pure noise signal — real vulns rare)
# + one real app per language (exercises framework request/DB/template sinks).
# NOT the vulnerable benchmark apps (DVWA/NodeGoat/OWASP-Benchmark) — those would
# legitimately light up injection rules and confound the noise signal.
# `subpath` bounds the scan for large repos (the main runtime lever). `ref` pins a
# tag for reproducibility when set; otherwise the default branch HEAD is recorded.
LANGS: dict[str, dict] = {
    "python": {
        "configs": ["python"],
        "exts": (".py",),
        "corpora": [
            {"name": "requests", "url": "https://github.com/psf/requests"},
            {"name": "flask", "url": "https://github.com/pallets/flask"},
            {"name": "fastapi", "url": "https://github.com/fastapi/fastapi"},
            {"name": "django", "url": "https://github.com/django/django", "subpath": "django"},
        ],
    },
    "java": {
        "configs": ["java"],
        "exts": (".java",),
        "corpora": [
            {"name": "spring-petclinic", "url": "https://github.com/spring-projects/spring-petclinic"},
            {"name": "guava", "url": "https://github.com/google/guava", "subpath": "guava/src"},
            {"name": "commons-lang", "url": "https://github.com/apache/commons-lang", "subpath": "src/main/java"},
        ],
    },
    # `javascript` drives BOTH the rules/javascript + rules/typescript configs over
    # the combined JS+TS corpora (mirrors the NodeGoat invocation in BENCHMARKS.md).
    "javascript": {
        "configs": ["javascript", "typescript"],
        "exts": (".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx"),
        "corpora": [
            {"name": "express", "url": "https://github.com/expressjs/express"},
            {"name": "lodash", "url": "https://github.com/lodash/lodash"},
            {"name": "nest", "url": "https://github.com/nestjs/nest", "subpath": "packages"},
            {"name": "strapi", "url": "https://github.com/strapi/strapi", "subpath": "packages/core"},
        ],
    },
    "go": {
        "configs": ["go"],
        "exts": (".go",),
        "corpora": [
            {"name": "gin", "url": "https://github.com/gin-gonic/gin"},
            {"name": "logrus", "url": "https://github.com/sirupsen/logrus"},
            {"name": "gorm", "url": "https://github.com/go-gorm/gorm"},
            {"name": "minio", "url": "https://github.com/minio/minio", "subpath": "cmd"},
        ],
    },
    "php": {
        "configs": ["php"],
        "exts": (".php",),
        "corpora": [
            {"name": "laravel-framework", "url": "https://github.com/laravel/framework", "subpath": "src/Illuminate"},
            {"name": "guzzle", "url": "https://github.com/guzzle/guzzle", "subpath": "src"},
            {"name": "monica", "url": "https://github.com/monicahq/monica", "subpath": "app"},
        ],
    },
    # --- app-shaped corpora added in the Wave-2 source-anchoring remediation.
    # Each was used as the per-language precision gate for its anchoring batch;
    # the pre-remediation finding counts are recorded in the batch commits.
    "typescript": {
        "configs": ["typescript"],
        "exts": (".ts", ".tsx"),
        "corpora": [
            {"name": "medusa", "url": "https://github.com/medusajs/medusa", "subpath": "packages/medusa"},
        ],
    },
    "csharp": {
        "configs": ["csharp"],
        "exts": (".cs",),
        "corpora": [
            {"name": "eshop", "url": "https://github.com/dotnet/eShop", "subpath": "src"},
            {"name": "OrchardCore", "url": "https://github.com/OrchardCMS/OrchardCore", "subpath": "src/OrchardCore"},
        ],
    },
    "ruby": {
        "configs": ["ruby"],
        "exts": (".rb",),
        "corpora": [
            {"name": "huginn", "url": "https://github.com/huginn/huginn", "subpath": "app"},
        ],
    },
    "kotlin": {
        "configs": ["kotlin"],
        "exts": (".kt",),
        "corpora": [
            {"name": "ktor-samples", "url": "https://github.com/ktorio/ktor-samples"},
        ],
    },
    "scala": {
        "configs": ["scala"],
        "exts": (".scala",),
        "corpora": [
            {"name": "play-samples", "url": "https://github.com/playframework/play-samples"},
        ],
    },
    "rust": {
        "configs": ["rust"],
        "exts": (".rs",),
        "corpora": [
            {"name": "actix-examples", "url": "https://github.com/actix/examples"},
        ],
    },
    "cpp": {
        "configs": ["cpp"],
        "exts": (".cc", ".cpp", ".cxx", ".hpp", ".h"),
        "corpora": [
            {"name": "drogon", "url": "https://github.com/drogonframework/drogon"},
        ],
    },
    "c": {
        "configs": ["c"],
        "exts": (".c", ".h"),
        "corpora": [
            {"name": "nginx", "url": "https://github.com/nginx/nginx", "subpath": "src"},
            {"name": "curl", "url": "https://github.com/curl/curl", "subpath": "lib"},
        ],
    },
    "solidity": {
        "configs": ["solidity"],
        "exts": (".sol",),
        "corpora": [
            {"name": "openzeppelin-contracts", "url": "https://github.com/OpenZeppelin/openzeppelin-contracts", "subpath": "contracts", "ref": "v5.1.0"},
            {"name": "seaport", "url": "https://github.com/ProjectOpenSea/seaport", "subpath": "contracts"},
        ],
    },
    # swift: no benign server-side Swift corpus wired yet (Vapor apps are scarce
    # and semgrep's swift support is limited); swift rules are gated by fixtures.
}

DEFAULT_LANGS = ["python", "java", "javascript", "go", "php", "typescript",
                 "csharp", "ruby", "kotlin", "scala", "rust", "cpp", "c",
                 "solidity"]

# Skip generated/minified/vendored trees that both blow runtime and inject false noise.
EXCLUDES = ["node_modules", "dist", "build", "vendor", ".git", "*.min.js",
            "*.bundle.js", "*.min.css", "test", "tests", "__tests__", "spec"]
EXCLUDE_DIRS = {"node_modules", "dist", "build", "vendor", ".git",
                "test", "tests", "__tests__", "spec"}

# Static-signal weights (LOW confidence / non-taint / no negative-guard / ERROR = riskier).
CONF_W = {"LOW": 1.0, "MEDIUM": 0.6, "HIGH": 0.3}
SEV_W = {"ERROR": 1.0, "WARNING": 0.7, "INFO": 0.4}
NEG_KEYS = {"pattern-not", "pattern-not-inside", "pattern-not-regex", "metavariable-pattern"}
# CWE categories where a non-taint pattern rule is especially FP-prone (dataflow needed).
FLOW_CATS = {"injection", "xss", "ssrf", "path-traversal", "deserialization", "xxe"}
NAME_LIKE_RE = re.compile(
    r"(?i)(password|passwd|pwd|secret|token|api[_-]?key|credential|priv(ate)?[_-]?key)")

MIN_FINDINGS = 15        # absolute floor so a tiny corpus can't promote a 3-hit rule
DENSITY_FLOOR = 1.0      # >= 1 finding / KLOC to qualify as SUPER_NOISY
PERCENTILE = 90


# ---------------------------------------------------------------- static signals
def _walk(node):
    """Yield every (key, value) pair in a nested dict/list rule body."""
    if isinstance(node, dict):
        for k, v in node.items():
            yield k, v
            yield from _walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from _walk(v)


def _rule_signals(rule: dict) -> dict:
    meta = rule.get("metadata") if isinstance(rule.get("metadata"), dict) else {}
    cwes = sorted(cwe_ids(meta))
    has_neg = False
    broad_regex = False
    for k, v in _walk(rule):
        if k in NEG_KEYS:
            has_neg = True
        if k == "pattern-regex" and isinstance(v, str):
            broad_regex = True
        if k == "metavariable-regex" and isinstance(v, dict):
            if NAME_LIKE_RE.search(str(v.get("regex", ""))):
                broad_regex = True
    return {
        "confidence": str(meta.get("confidence", "MEDIUM")).upper(),
        "severity": str(rule.get("severity", "WARNING")).upper(),
        "mode": "taint" if rule.get("mode") == "taint" else "pattern",
        "has_pattern_not": has_neg,
        "broad_regex": broad_regex,
        "cwe": cwes,
        "category": CWE_CATEGORY.get(cwes[0], "") if cwes else "",
    }


def build_static_index() -> dict[str, dict]:
    """rule_id -> static signals, by walking rules/ once."""
    idx: dict[str, dict] = {}
    for dirpath, _d, files in os.walk(RULES):
        for fn in sorted(files):
            if not fn.endswith((".yml", ".yaml")):
                continue
            try:
                data = yaml.safe_load(
                    open(os.path.join(dirpath, fn), encoding="utf-8", errors="ignore"))
            except yaml.YAMLError:
                continue
            for rule in (data or {}).get("rules", []) or []:
                if isinstance(rule, dict) and rule.get("id"):
                    idx[rule["id"]] = _rule_signals(rule)
    return idx


# ---------------------------------------------------------------- corpus / LOC
def scan_root(lang: str, corpus: dict) -> str:
    base = os.path.join(NOISE_VENDOR, lang, corpus["name"])
    return os.path.join(base, corpus["subpath"]) if corpus.get("subpath") else base


def count_kloc(paths, exts) -> tuple[int, int]:
    """(files, physical_lines) of in-scope source files under `paths`."""
    files = lines = 0
    for p in paths:
        for dirpath, dirnames, fnames in os.walk(p):
            dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS]
            for fn in fnames:
                if fn.endswith(exts) and not fn.endswith(".min.js"):
                    files += 1
                    try:
                        with open(os.path.join(dirpath, fn), "rb") as fh:
                            lines += sum(1 for _ in fh)
                    except OSError:
                        pass
    return files, lines


def git_head(d: str) -> str | None:
    try:
        p = subprocess.run(["git", "-C", d, "rev-parse", "--short", "HEAD"],
                           capture_output=True, text=True, timeout=15)
        return p.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


# ---------------------------------------------------------------- scan
def resolve_engine(explicit: str | None) -> str:
    if explicit:
        return explicit
    env = os.environ.get("VYGL_NOISE_SEMGREP")
    if env:
        return env
    for cand in ("opengrep", "semgrep"):
        found = shutil.which(cand)
        if found:
            return found
    return "opengrep"


def engine_version(engine: str) -> str:
    try:
        p = subprocess.run([engine, "--version"], capture_output=True, text=True, timeout=30)
        return (p.stdout or p.stderr).strip().splitlines()[0] if (p.stdout or p.stderr) else "?"
    except (OSError, subprocess.SubprocessError, IndexError):
        return "?"


def scan_lang(lang: str, engine: str, scan_paths: list[str], from_cache: bool) -> dict:
    """Run the prod-parity engine command over scan_paths; cache + return parsed JSON."""
    os.makedirs(CACHE_DIR, exist_ok=True)
    out_json = os.path.join(CACHE_DIR, f"{lang}.json")
    if from_cache and os.path.isfile(out_json):
        try:
            return json.load(open(out_json))
        except json.JSONDecodeError:
            pass
    cmd = [engine, "scan", "--json", "--no-strict",
           "--metrics", "off", "--no-git-ignore", "--timeout", "30",
           "--max-target-bytes", "2000000"]
    # --taint-intrafile is the opengrep prod-parity flag; semgrep OSS runs taint
    # rules intrafile by default (its --pro-intrafile needs Pro), so omit it there.
    if "opengrep" in os.path.basename(engine):
        cmd.insert(3, "--taint-intrafile")
    for ex in EXCLUDES:
        cmd += ["--exclude", ex]
    for name in LANGS[lang]["configs"]:
        cmd += ["--config", os.path.join(RULES, name)]
    cmd += scan_paths
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
        open(out_json, "w").write(p.stdout or "{}")
        return json.loads(p.stdout or "{}")
    except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        print(f"   ! scan failed ({lang}): {e}", file=sys.stderr)
        return {"results": [], "errors": [{"message": str(e)}]}


# ---------------------------------------------------------------- metrics
def percentile(vals: list[float], pct: int) -> float:
    if not vals:
        return 0.0
    s = sorted(vals)
    k = max(0, math.ceil(pct / 100 * len(s)) - 1)
    return s[k]


def metrics_for_lang(lang: str, results: list[dict], kloc: float,
                     roots: list[tuple[str, str]], static: dict) -> list[dict]:
    """Aggregate engine results into one row per firing rule (check_id)."""
    by_rule_files: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    by_rule_projects: dict[str, set] = collections.defaultdict(set)
    for r in results:
        rid = r.get("check_id")
        if not rid:
            continue
        # semgrep namespaces check_id with the --config path (e.g.
        # `rules.python.exec.vygl.python.exec.os-popen2`); recover the bare id.
        if "vygl." in rid:
            rid = rid[rid.index("vygl."):]
        ap = os.path.abspath(r["path"])
        by_rule_files[rid][ap] += 1
        for name, root in roots:
            if ap.startswith(root):
                by_rule_projects[rid].add(name)
                break
    rows = []
    for rid, fc in by_rule_files.items():
        findings = sum(fc.values())
        top = fc.most_common(3)
        sig = static.get(rid, {
            "confidence": "MEDIUM", "severity": "WARNING", "mode": "pattern",
            "has_pattern_not": False, "broad_regex": False, "cwe": [], "category": ""})
        rows.append({
            "rule_id": rid,
            "language": lang,
            "cwe": sig["cwe"],
            "category": sig["category"],
            "confidence": sig["confidence"],
            "severity": sig["severity"],
            "mode": sig["mode"],
            "has_pattern_not": sig["has_pattern_not"],
            "broad_regex": sig["broad_regex"],
            "findings": findings,
            "density": round(findings / kloc, 3) if kloc else 0.0,
            "projects": len(by_rule_projects[rid]),
            "n_files": len(fc),
            "top_file_share": round(top[0][1] / findings, 3) if findings else 0.0,
            "top_files": [[os.path.relpath(p, REPO), n] for p, n in top],
        })
    return rows


def recommended_action(r: dict, p90: float) -> str:
    if r["broad_regex"] and not r["has_pattern_not"]:
        return "tighten (add pattern-not / metavariable-pattern)"
    if r["mode"] != "taint" and r["category"] in FLOW_CATS:
        return "gate behind verifier or convert to taint"
    if r["severity"] == "ERROR" and r["confidence"] == "LOW":
        return "downgrade severity"
    if r["top_file_share"] > 0.8:
        return "inspect single file; likely localized"
    if r["projects"] >= 3 and r["density"] >= 3 * p90:
        return "split or disable (extreme broad noise)"
    return "gate behind verifier"


def score_and_tag(rows: list[dict], p90: float, min_findings: int) -> None:
    """Compute risk_score + tags + action in place; rows are one language's rows."""
    for r in rows:
        conf_w = CONF_W.get(r["confidence"], 0.6)
        sev_w = SEV_W.get(r["severity"], 0.7)
        taint_w = 0.4 if r["mode"] == "taint" else 1.0
        notneg_w = 0.6 if r["has_pattern_not"] else 1.0
        regex_w = 1.15 if r["broad_regex"] else 1.0
        static_w = conf_w * notneg_w * sev_w * regex_w * taint_w

        volume = math.log10(1 + r["findings"]) + 2.0 * math.log10(1 + r["density"])
        breadth = 0.5 * (r["projects"] - 1)
        concentr = 1.0 - r["top_file_share"]
        r["static_weight"] = round(static_w, 3)
        r["risk_score"] = round((volume + breadth + concentr) * (0.5 + static_w) * 100)

        tags = []
        if (r["density"] >= p90 and r["density"] >= DENSITY_FLOOR and r["projects"] >= 2
                and r["top_file_share"] <= 0.8 and r["findings"] >= min_findings):
            tags.append("SUPER_NOISY")
        if (r["mode"] != "taint" and r["confidence"] == "LOW"
                and not r["has_pattern_not"] and r["severity"] == "ERROR"):
            tags.append("HIGH_RISK_PROFILE")
        if r["top_file_share"] > 0.8 and r["findings"] >= min_findings:
            tags.append("CONCENTRATED")
        if (r["projects"] == 1 and r["density"] >= p90 and r["findings"] >= min_findings
                and "CONCENTRATED" not in tags):
            tags.append("LOCALIZED")
        r["tags"] = tags
        r["recommended_action"] = recommended_action(r, p90)


# ---------------------------------------------------------------- reports
def write_reports(per_lang: list[dict], out_dir: str) -> tuple[str, str]:
    rows = [r for L in per_lang for r in L["rows"]]
    rows.sort(key=lambda r: (-r["risk_score"], r["language"], r["rule_id"]))

    def count_tag(tag):
        return sum(1 for r in rows if tag in r["tags"])

    engine = per_lang[0]["engine"] if per_lang else ""
    report = {
        "meta": {
            "engine": engine,
            "engine_version": per_lang[0]["engine_version"] if per_lang else "",
            "taint_intrafile": "opengrep" in os.path.basename(engine),
            "percentile": PERCENTILE,
            "min_findings": MIN_FINDINGS,
            "corpora": [c for L in per_lang for c in L["corpora"]],
        },
        "summary": [{k: L[k] for k in (
            "language", "repos", "files_scanned", "lines_scanned", "kloc",
            "total_findings", "firing_rules", "super_noisy", "high_risk_profile",
            "p90_density", "scan_errors")} for L in per_lang],
        "totals": {
            "super_noisy": count_tag("SUPER_NOISY"),
            "high_risk_profile": count_tag("HIGH_RISK_PROFILE"),
            "concentrated": count_tag("CONCENTRATED"),
            "localized": count_tag("LOCALIZED"),
        },
        "rows": rows,
    }
    jpath = os.path.join(out_dir, "noise_report.json")
    json.dump(report, open(jpath, "w"), indent=2)

    def flags(r):
        f = [f"conf={r['confidence']}", r["mode"], r["severity"]]
        if not r["has_pattern_not"]:
            f.append("no-pattern-not")
        if r["broad_regex"]:
            f.append("broad-regex")
        return " ".join(f)

    L = []
    L.append("# vygl rule-noise report\n")
    L.append("Each rule ranked by how loudly it fires on real, **mostly-benign** open-source code "
             "(see `docs/NOISE.md`). On clean code, finding-volume is a false-positive proxy — this "
             "surfaces the *outlier* rules that would overwhelm the downstream verifier in production. "
             "Deterministic, LLM-free.\n")
    m = report["meta"]
    flag_note = "`--taint-intrafile`" if m["taint_intrafile"] else "semgrep intrafile-taint default"
    L.append(f"Engine: `{m['engine']}` {m['engine_version']} ({flag_note}). "
             f"Super-noisy gate: density ≥ per-lang P{m['percentile']} & ≥{DENSITY_FLOOR}/KLOC, "
             f"breadth ≥ 2 repos, ≤80% single-file, ≥{m['min_findings']} findings.\n")
    t = report["totals"]
    L.append(f"**Super-noisy: {t['super_noisy']}** · high-risk-profile: {t['high_risk_profile']} · "
             f"concentrated: {t['concentrated']} · localized: {t['localized']}\n")

    L.append("## Per-language summary\n")
    L.append("| lang | repos | files | KLOC | findings | firing rules | super-noisy | high-risk | p90 dens | scan_err |")
    L.append("|------|------:|------:|-----:|---------:|-------------:|------------:|----------:|---------:|---------:|")
    for s in report["summary"]:
        L.append(f"| {s['language']} | {s['repos']} | {s['files_scanned']} | {s['kloc']} | "
                 f"{s['total_findings']} | {s['firing_rules']} | {s['super_noisy']} | "
                 f"{s['high_risk_profile']} | {s['p90_density']} | {s['scan_errors']} |")

    def section(title, predicate, limit=200):
        sel = [r for r in rows if predicate(r)]
        L.append(f"\n## {title} — {len(sel)}\n")
        for r in sel[:limit]:
            cwe = ("CWE-" + "/".join(str(c) for c in r["cwe"])) if r["cwe"] else "CWE?"
            L.append(f"- **[{r['risk_score']}] {r['language']} `{r['rule_id']}`** — "
                     f"{r['findings']} findings, {r['density']}/KLOC, breadth={r['projects']} repos, "
                     f"top-file={int(r['top_file_share']*100)}% · {cwe}")
            L.append(f"  - {flags(r)} → **{r['recommended_action']}**")
            if r["top_files"]:
                tf = ", ".join(f"`{p}`×{n}" for p, n in r["top_files"])
                L.append(f"  - top files: {tf}")

    section("Super-noisy (ranked)", lambda r: "SUPER_NOISY" in r["tags"])
    section("High-risk static profile (non-taint · LOW · no pattern-not · ERROR)",
            lambda r: "HIGH_RISK_PROFILE" in r["tags"] and "SUPER_NOISY" not in r["tags"])
    section("Concentrated / Localized (single-file or single-repo — inspect, don't disable)",
            lambda r: ("CONCENTRATED" in r["tags"] or "LOCALIZED" in r["tags"])
            and "SUPER_NOISY" not in r["tags"], limit=100)

    mpath = os.path.join(out_dir, "noise_report.md")
    open(mpath, "w").write("\n".join(L) + "\n")
    return jpath, mpath


# ---------------------------------------------------------------- fetch
def print_fetch(langs: list[str]) -> None:
    print("#!/bin/sh")
    print("# Clone mostly-benign noise corpora into vendor/noise/ (idempotent, shallow).")
    print(f"set -e")
    for lang in langs:
        for c in LANGS[lang]["corpora"]:
            dest = f"vendor/noise/{lang}/{c['name']}"
            ref = f" --branch {c['ref']}" if c.get("ref") else ""
            print(f"test -d {dest} || git clone --depth 1{ref} {c['url']} {dest}")


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--langs", nargs="*", default=DEFAULT_LANGS)
    ap.add_argument("--engine", default=None, help="scan engine (default: opengrep then semgrep)")
    ap.add_argument("--from-cache", action="store_true",
                    help="re-score from benchmark/corpora/noise/<lang>.json without rescanning")
    ap.add_argument("--percentile", type=int, default=PERCENTILE)
    ap.add_argument("--min-findings", type=int, default=MIN_FINDINGS)
    ap.add_argument("--out-dir", default=os.path.join(REPO, "benchmark"))
    ap.add_argument("--print-fetch", action="store_true",
                    help="emit the git-clone block for the corpora and exit")
    args = ap.parse_args()

    if args.print_fetch:
        print_fetch(args.langs)
        return 0

    engine = resolve_engine(args.engine)
    if not (shutil.which(engine) or os.path.isfile(engine)):
        print(f"WARNING: scan engine not found: {engine}. Install opengrep "
              f"(prod parity) or pass --engine / set $VYGL_NOISE_SEMGREP.", file=sys.stderr)
    ver = engine_version(engine)
    print(f"engine: {engine} ({ver})", flush=True)

    static = build_static_index()
    print(f"indexed {len(static)} rules for static signals", flush=True)

    per_lang = []
    for lang in args.langs:
        if lang not in LANGS:
            print(f"   ! unknown lang {lang}, skipping", file=sys.stderr)
            continue
        print(f"== {lang} ==", flush=True)
        roots, corpora_meta, scan_paths = [], [], []
        for c in LANGS[lang]["corpora"]:
            root = scan_root(lang, c)
            base = os.path.join(NOISE_VENDOR, lang, c["name"])
            if not os.path.isdir(root):
                print(f"   ! missing corpus {root} (run make noise-fetch)", file=sys.stderr)
                continue
            files, lines = count_kloc([root], LANGS[lang]["exts"])
            roots.append((c["name"], os.path.abspath(root)))
            scan_paths.append(root)
            corpora_meta.append({"lang": lang, "name": c["name"], "url": c["url"],
                                 "ref": git_head(base), "scan_path": os.path.relpath(root, REPO),
                                 "files": files, "lines": lines})
        if not scan_paths:
            print(f"   ! no corpora for {lang}; skipping", file=sys.stderr)
            continue

        data = scan_lang(lang, engine, scan_paths, args.from_cache)
        results = data.get("results", [])
        scan_errors = len(data.get("errors", []))
        files_scanned = sum(c["files"] for c in corpora_meta)
        lines_scanned = sum(c["lines"] for c in corpora_meta)
        kloc = lines_scanned / 1000

        rows = metrics_for_lang(lang, results, kloc, roots, static)
        p90 = percentile([r["density"] for r in rows], args.percentile)
        score_and_tag(rows, p90, args.min_findings)
        rows.sort(key=lambda r: (-r["risk_score"], r["rule_id"]))

        super_noisy = sum(1 for r in rows if "SUPER_NOISY" in r["tags"])
        high_risk = sum(1 for r in rows if "HIGH_RISK_PROFILE" in r["tags"])
        per_lang.append({
            "language": lang, "engine": engine, "engine_version": ver,
            "repos": len(corpora_meta), "files_scanned": files_scanned,
            "lines_scanned": lines_scanned, "kloc": round(kloc, 1),
            "total_findings": len(results), "firing_rules": len(rows),
            "super_noisy": super_noisy, "high_risk_profile": high_risk,
            "p90_density": round(p90, 3), "scan_errors": scan_errors,
            "corpora": corpora_meta, "rows": rows,
        })
        print(f"   findings={len(results)} firing_rules={len(rows)} kloc={kloc:.1f} "
              f"super_noisy={super_noisy} high_risk={high_risk} p90_dens={p90:.2f} "
              f"scan_err={scan_errors}", flush=True)

    if not per_lang:
        print("no languages scanned (corpora missing? run make noise-fetch)", file=sys.stderr)
        return 1
    jpath, mpath = write_reports(per_lang, args.out_dir)
    t = json.load(open(jpath))["totals"]
    print(f"\nSUPER-NOISY: {t['super_noisy']} · high-risk-profile: {t['high_risk_profile']} · "
          f"concentrated: {t['concentrated']} · localized: {t['localized']}")
    print(f"wrote {os.path.relpath(jpath, REPO)} and {os.path.relpath(mpath, REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
