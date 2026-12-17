#!/usr/bin/env python3
"""ORGANIC recall-gap harness: where do vygl-rules miss what semgrep-rules catch,
on *real application code* rather than on either ruleset's own fixtures?

Motivation. `semgrep_gap.py` diffs the two rulesets over semgrep's paired fixtures.
Those fixtures are written by the oracle's authors, in the oracle's world, so they
measure "can vygl reproduce semgrep's test suite". HELDOUT-VALIDATION.md §3.1 showed
the same blind spot from the other side: a library is not a representative sample of
the code customers scan. This harness closes that loop for RECALL:

    run BOTH rulesets over the same organic corpora (real apps + libraries +
    deliberately-vulnerable apps), then treat every *security* finding the oracle
    reports that vygl does not report at the same site as a recall-gap candidate.

A candidate is not automatically a true positive -- Semgrep CE runs ~11.5% precision
on this kind of code. It IS evidence of a detection *capability* the competitor has
and vygl does not, which is exactly the axis this loop optimises ("recall first").
Adjudication of each cluster happens downstream, in the loop ledger.

Coverage semantics, in decreasing strictness:
    exact     vygl finding on the oracle's line, >=1 shared CWE
    window    vygl finding within +-W lines, >=1 shared CWE
    agnostic  vygl finding on the oracle's line, no shared CWE (same defect, other
              taxonomy -- credited, but counted separately so the split is visible)
    MISSED    nothing from vygl in the window

Outputs benchmark/recall_gap_report.{json,md} and a per-run snapshot under
benchmark/corpora/recall/ so consecutive loop iterations can be differenced
(plateau detection).

    python benchmark/recall_gap.py --langs python go --refresh
    VYGL_RECALL_ENGINE=opengrep VYGL_ORACLE_ENGINE=semgrep python benchmark/recall_gap.py
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import shutil
import subprocess
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ingest"))
from ingest import CWE_CATEGORY, cwe_ids  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = os.path.join(REPO, "rules")
ORACLE = os.path.join(REPO, "vendor", "semgrep-rules")
NOISE = os.path.join(REPO, "vendor", "noise")
CACHE = os.path.join(REPO, "benchmark", "corpora", "recall")

PY = (".py",)
JAVA = (".java",)
JSTS = (".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx")
GO = (".go",)
PHP = (".php",)
CS = (".cs",)
RB = (".rb",)
KT = (".kt",)
SC = (".scala",)
RS = (".rs",)
CPP = (".cc", ".cpp", ".cxx", ".hpp")
C = (".c", ".h")
SOL = (".sol",)

# (corpus id, path under vendor/noise, rule configs, exts, kind)
#   lib   mature library      -- pure capability signal, real vulns rare
#   app   real application    -- exercises framework request/DB/template sinks
#   vuln  deliberately vulnerable app -- dense ground-truth-adjacent signal
CORPORA = [
    ("python/requests",   "python/requests",              ["python"], PY,   "lib"),
    ("python/flask",      "python/flask",                 ["python"], PY,   "lib"),
    ("python/fastapi",    "python/fastapi",               ["python"], PY,   "lib"),
    ("python/django",     "python/django/django",         ["python"], PY,   "lib"),
    ("python/saleor",     "saleor/saleor",                ["python"], PY,   "app"),
    ("java/petclinic",    "java/spring-petclinic",        ["java"],   JAVA, "app"),
    ("java/guava",        "java/guava/guava/src",         ["java"],   JAVA, "lib"),
    ("java/commons-lang", "java/commons-lang/src/main/java", ["java"], JAVA, "lib"),
    ("java/shopizer",     "shopizer",                     ["java"],   JAVA, "app"),
    ("java/webgoat",      "webgoat",                      ["java"],   JAVA, "vuln"),
    ("js/express",        "javascript/express",           ["javascript", "typescript"], JSTS, "lib"),
    ("js/lodash",         "javascript/lodash",            ["javascript", "typescript"], JSTS, "lib"),
    ("js/nest",           "javascript/nest/packages",     ["javascript", "typescript"], JSTS, "lib"),
    ("js/strapi",         "javascript/strapi/packages/core", ["javascript", "typescript"], JSTS, "app"),
    ("js/ghost",          "ghost/apps",                   ["javascript", "typescript"], JSTS, "app"),
    ("js/medusa",         "medusa/packages",              ["javascript", "typescript"], JSTS, "app"),
    ("js/juice-shop",     "juice-shop",                   ["javascript", "typescript"], JSTS, "vuln"),
    ("js/nodegoat",       "nodegoat",                     ["javascript", "typescript"], JSTS, "vuln"),
    ("go/gin",            "go/gin",                       ["go"],     GO,   "lib"),
    ("go/gorm",           "go/gorm",                      ["go"],     GO,   "lib"),
    ("go/logrus",         "go/logrus",                    ["go"],     GO,   "lib"),
    ("go/minio",          "go/minio/cmd",                 ["go"],     GO,   "app"),
    ("go/gitea",          "gitea",                        ["go"],     GO,   "app"),
    ("php/laravel",       "php/laravel-framework/src/Illuminate", ["php"], PHP, "lib"),
    ("php/guzzle",        "php/guzzle/src",               ["php"],    PHP,  "lib"),
    ("php/monica",        "php/monica/app",               ["php"],    PHP,  "app"),
    ("csharp/eshop",      "eshop/src",                    ["csharp"], CS,   "app"),
    ("ruby/huginn",       "huginn/app",                   ["ruby"],   RB,   "app"),
    ("kotlin/ktor",       "ktor-samples",                 ["kotlin"], KT,   "app"),
    ("scala/play",        "play-samples",                 ["scala"],  SC,   "app"),
    ("rust/actix",        "actix-examples",               ["rust"],   RS,   "app"),
    ("cpp/drogon",        "drogon",                       ["cpp"],    CPP,  "lib"),
    ("solidity/oz",       "openzeppelin-contracts/contracts", ["solidity"], SOL, "lib"),
    ("solidity/seaport",  "seaport/contracts",            ["solidity"], SOL, "lib"),
]

# language bucket -> configs (one scan per bucket over all its corpora)
BUCKET_OF = {
    "python": "python", "java": "java", "javascript": "javascript",
    "typescript": "javascript", "go": "go", "php": "php", "csharp": "csharp",
    "ruby": "ruby", "kotlin": "kotlin", "scala": "scala", "rust": "rust",
    "cpp": "cpp", "c": "c", "solidity": "solidity",
}

EXCLUDES = ["node_modules", "dist", "build", ".git", "*.min.js", "*.bundle.js",
            "*.min.css", "*.map", "third_party", "site-packages"]

TIER = {
    "injection": 3, "deserialization": 3, "ssrf": 3, "path-traversal": 3,
    "xxe": 3, "xss": 3, "dangerous-api": 3, "memory": 3, "format-string": 3,
    "crypto": 2, "authorization": 2, "secrets": 2, "race": 2, "filesystem": 2,
    "info-exposure": 1, "audit": 1,
}


# --------------------------------------------------------------------- engine
def resolve_engine(explicit: str | None, prefer: tuple[str, ...], env_key: str) -> str:
    """Each ruleset is scored on its OWN production engine: vygl on opengrep (what
    the platform ships), semgrep-rules on semgrep (what its authors target). Scoring
    a ruleset on a foreign engine measures engine compatibility, not rule recall."""
    if explicit:
        return os.path.expanduser(explicit)
    env = os.environ.get(env_key)
    if env:
        return os.path.expanduser(env)
    for c in prefer:
        p = shutil.which(c)
        if p and _engine_ok(p):
            return p
    return prefer[0]


def _engine_ok(path: str) -> bool:
    try:
        p = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=60)
        return p.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def engine_version(engine: str) -> str:
    try:
        p = subprocess.run([engine, "--version"], capture_output=True, text=True, timeout=60)
        return ((p.stdout or p.stderr).strip().splitlines() or ["?"])[0]
    except (OSError, subprocess.SubprocessError):
        return "?"


def scan(engine: str, configs: list[str], base: str, paths: list[str],
         out_json: str, refresh: bool, jobs: int, timeout: int) -> dict:
    """Run `engine scan` with `configs` resolved under `base` over `paths`; cache JSON."""
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    if not refresh and os.path.isfile(out_json):
        try:
            return json.load(open(out_json))
        except json.JSONDecodeError:
            pass
    is_og = "opengrep" in os.path.basename(engine)
    # --x-ignore-semgrepignore-files: the corpora live under vendor/noise/, and the
    # engines' default .semgrepignore drops anything under a `vendor/` path — without
    # this, opengrep silently scans 0 files. Passed to BOTH sides so the target set is
    # identical and the comparison stays symmetric.
    cmd = [engine, "scan", "--json", "--no-strict", "--x-ignore-semgrepignore-files",
           "--no-git-ignore", "--timeout", "30", "--max-target-bytes", "2000000",
           "--jobs", str(jobs)]
    # --taint-intrafile is the opengrep prod-parity flag and opengrep has no
    # --metrics; semgrep OSS runs taint intrafile by default and needs --metrics off.
    cmd += ["--taint-intrafile"] if is_og else ["--metrics", "off"]
    for ex in EXCLUDES:
        cmd += ["--exclude", ex]
    for c in configs:
        cmd += ["--config", os.path.join(base, c)]
    cmd += paths
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        data = json.loads(p.stdout or "{}")
    except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        print(f"   ! scan failed: {e}", file=sys.stderr)
        data = {"results": [], "errors": [{"message": str(e)}]}
    data["_elapsed_s"] = round(time.time() - t0, 1)
    json.dump(data, open(out_json, "w"))
    return data


# ------------------------------------------------------------------- matching
def corpus_of(path: str, index: list[tuple[str, str]]) -> str:
    for cid, root in index:
        if path.startswith(root):
            return cid
    return "?"


def is_security(res: dict) -> bool:
    md = (res.get("extra") or {}).get("metadata") or {}
    cat = str(md.get("category", "")).lower()
    if cat:
        return cat == "security"
    # semgrep-rules always tags category; anything untagged is out of scope
    return False


def finding_cwes(res: dict) -> set[str]:
    md = (res.get("extra") or {}).get("metadata") or {}
    return set(cwe_ids(md))


def build_vygl_index(results: list[dict]) -> dict[str, list[tuple[int, set[str], str]]]:
    idx: dict[str, list[tuple[int, set[str], str]]] = collections.defaultdict(list)
    for r in results:
        idx[r.get("path", "")].append(
            (int((r.get("start") or {}).get("line", 0)), finding_cwes(r), r.get("check_id", "")))
    return idx


def classify(res: dict, vidx: dict, window: int) -> tuple[str, str]:
    """-> (verdict, covering vygl rule id)"""
    path = res.get("path", "")
    line = int((res.get("start") or {}).get("line", 0))
    ocwe = finding_cwes(res)
    hits = vidx.get(path, [])
    same_line_any = None
    win_shared = None
    for vline, vcwe, vrule in hits:
        shared = bool(ocwe & vcwe)
        if vline == line and shared:
            return "exact", vrule
        if abs(vline - line) <= window and shared and win_shared is None:
            win_shared = vrule
        if vline == line and same_line_any is None:
            same_line_any = vrule
    if win_shared:
        return "window", win_shared
    if same_line_any:
        return "agnostic", same_line_any
    return "missed", ""


# ---------------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", nargs="*", default=None, help="language buckets to run")
    ap.add_argument("--window", type=int, default=3)
    ap.add_argument("--refresh", action="store_true", help="force rescan (ignore cache)")
    ap.add_argument("--refresh-vygl", action="store_true",
                    help="rescan only the vygl side (rules changed, oracle did not)")
    ap.add_argument("--vygl-engine", default=None, help="engine for rules/ (default opengrep)")
    ap.add_argument("--oracle-engine", default=None, help="engine for the oracle (default semgrep)")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 4) - 2))
    ap.add_argument("--scan-timeout", type=int, default=7200)
    ap.add_argument("--top", type=int, default=60)
    ap.add_argument("--tag", default="", help="label for this run's snapshot")
    ap.add_argument("--compare", action="store_true",
                    help="diff the two most recent snapshots and exit (loop delta)")
    args = ap.parse_args()

    if args.compare:
        return compare()

    veng = resolve_engine(args.vygl_engine, ("opengrep", "semgrep"), "VYGL_RECALL_ENGINE")
    oeng = resolve_engine(args.oracle_engine, ("semgrep", "opengrep"), "VYGL_ORACLE_ENGINE")
    vver, over = engine_version(veng), engine_version(oeng)
    print(f"vygl engine:   {veng} ({vver})\noracle engine: {oeng} ({over})  jobs={args.jobs}")

    buckets: dict[str, dict] = collections.defaultdict(
        lambda: {"configs": [], "paths": [], "index": [], "exts": set()})
    for cid, rel, configs, exts, kind in CORPORA:
        bucket = BUCKET_OF[configs[0]]
        if args.langs and bucket not in args.langs:
            continue
        root = os.path.join(NOISE, rel)
        if not os.path.isdir(root):
            print(f"   - skip {cid}: {root} absent", file=sys.stderr)
            continue
        b = buckets[bucket]
        for c in configs:
            if c not in b["configs"]:
                b["configs"].append(c)
        b["paths"].append(root)
        b["index"].append((cid, root))
        b["exts"] |= set(exts)

    run = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "tag": args.tag,
        "vygl_engine": veng, "vygl_engine_version": vver,
        "oracle_engine": oeng, "oracle_engine_version": over, "window": args.window,
        "vygl_commit": _git(REPO), "oracle_commit": _git(ORACLE),
        "langs": {}, "clusters": {},
    }

    all_missed: list[dict] = []
    for bucket in sorted(buckets):
        b = buckets[bucket]
        print(f"\n== {bucket}: {len(b['paths'])} corpora, configs={b['configs']}")
        v = scan(veng, b["configs"], RULES, b["paths"],
                 os.path.join(CACHE, f"{bucket}.vygl.json"),
                 args.refresh or args.refresh_vygl, args.jobs, args.scan_timeout)
        o = scan(oeng, b["configs"], ORACLE, b["paths"],
                 os.path.join(CACHE, f"{bucket}.oracle.json"),
                 args.refresh, args.jobs, args.scan_timeout)
        vres = v.get("results", []) or []
        ores = [r for r in (o.get("results", []) or []) if is_security(r)]
        vidx = build_vygl_index(vres)
        counts = collections.Counter()
        for r in ores:
            verdict, by = classify(r, vidx, args.window)
            counts[verdict] += 1
            if verdict == "missed":
                md = (r.get("extra") or {}).get("metadata") or {}
                cwes = sorted(finding_cwes(r))
                all_missed.append({
                    "lang": bucket,
                    "oracle_rule": r.get("check_id", ""),
                    "cwe": cwes,
                    "category": CWE_CATEGORY.get(cwes[0], "") if cwes else "",
                    "severity": (r.get("extra") or {}).get("severity", ""),
                    "confidence": str(md.get("confidence", "")),
                    "path": r.get("path", ""),
                    "line": int((r.get("start") or {}).get("line", 0)),
                    "corpus": corpus_of(r.get("path", ""), b["index"]),
                    "snippet": ((r.get("extra") or {}).get("lines") or "").strip()[:200],
                })
        tot = sum(counts.values())
        cov = counts["exact"] + counts["window"] + counts["agnostic"]
        run["langs"][bucket] = {
            "oracle_security_findings": tot,
            "exact": counts["exact"], "window": counts["window"],
            "agnostic": counts["agnostic"], "missed": counts["missed"],
            "coverage_pct": round(100.0 * cov / tot, 1) if tot else 0.0,
            "vygl_findings": len(vres),
            "vygl_scan_s": v.get("_elapsed_s"), "oracle_scan_s": o.get("_elapsed_s"),
            "vygl_errors": len(v.get("errors", []) or []),
            "oracle_errors": len(o.get("errors", []) or []),
            "vygl_scanned_files": len((v.get("paths") or {}).get("scanned", [])),
            "oracle_scanned_files": len((o.get("paths") or {}).get("scanned", [])),
        }
        print(f"   oracle security={tot}  covered={cov} ({run['langs'][bucket]['coverage_pct']}%)"
              f"  missed={counts['missed']}  vygl_total={len(vres)}")

    # ---- cluster the misses by oracle rule
    by_rule: dict[str, list[dict]] = collections.defaultdict(list)
    for m in all_missed:
        by_rule[m["oracle_rule"]].append(m)
    clusters = []
    for rule, ms in by_rule.items():
        cwes = sorted({c for m in ms for c in m["cwe"]})
        cat = ms[0]["category"]
        files = {m["path"] for m in ms}
        corpora = sorted({m["corpus"] for m in ms})
        clusters.append({
            "oracle_rule": rule, "lang": ms[0]["lang"], "cwe": cwes, "category": cat,
            "count": len(ms), "files": len(files), "corpora": corpora,
            "severity": ms[0]["severity"], "confidence": ms[0]["confidence"],
            "priority": TIER.get(cat, 1) * 100 + min(len(files), 40) * 2 + min(len(ms), 20),
            "examples": [{"path": m["path"], "line": m["line"], "snippet": m["snippet"]}
                         for m in ms[:4]],
        })
    clusters.sort(key=lambda c: (-c["priority"], -c["count"]))
    run["clusters"] = clusters
    run["totals"] = {
        "oracle_security_findings": sum(l["oracle_security_findings"] for l in run["langs"].values()),
        "covered": sum(l["exact"] + l["window"] + l["agnostic"] for l in run["langs"].values()),
        "missed": sum(l["missed"] for l in run["langs"].values()),
        "clusters": len(clusters),
        "vygl_findings": sum(l["vygl_findings"] for l in run["langs"].values()),
    }
    t = run["totals"]
    t["coverage_pct"] = round(100.0 * t["covered"] / t["oracle_security_findings"], 1) \
        if t["oracle_security_findings"] else 0.0

    os.makedirs(CACHE, exist_ok=True)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    snap = os.path.join(CACHE, f"run-{stamp}{('-' + args.tag) if args.tag else ''}.json")
    json.dump(run, open(snap, "w"), indent=1)
    json.dump(run, open(os.path.join(REPO, "benchmark", "recall_gap_report.json"), "w"), indent=1)
    write_md(run, args.top, os.path.join(REPO, "benchmark", "recall_gap_report.md"))
    print(f"\nTOTAL oracle-security={t['oracle_security_findings']} covered={t['covered']} "
          f"({t['coverage_pct']}%) missed={t['missed']} clusters={t['clusters']}")
    print(f"snapshot: {snap}")
    return 0


def compare(n: int = 2) -> int:
    """Diff the n most recent snapshots -- the loop's plateau signal.

    Per iteration we care about two numbers: coverage_pct (did the fix land?) and
    vygl_findings (what did it cost?). A loop iteration that moves coverage by less
    than the run-to-run noise of the engine has plateaued.
    """
    snaps = sorted(f for f in os.listdir(CACHE) if f.startswith("run-") and f.endswith(".json"))
    if len(snaps) < 2:
        print(f"need >=2 snapshots in {CACHE}, have {len(snaps)}")
        return 1
    runs = [json.load(open(os.path.join(CACHE, f))) for f in snaps[-n:]]
    print(f"{'snapshot':<34}{'oracle sec':>11}{'covered':>9}{'cov%':>8}{'missed':>8}{'vygl':>9}")
    for f, r in zip(snaps[-n:], runs):
        t = r["totals"]
        print(f"{f[:33]:<34}{t['oracle_security_findings']:>11}{t['covered']:>9}"
              f"{t['coverage_pct']:>7.1f}%{t['missed']:>8}{t['vygl_findings']:>9}")
    a, b = runs[-2]["totals"], runs[-1]["totals"]
    dcov = b["coverage_pct"] - a["coverage_pct"]
    dfind = b["vygl_findings"] - a["vygl_findings"]
    dmiss = b["missed"] - a["missed"]
    print(f"\nDELTA  coverage {dcov:+.1f} pt   missed {dmiss:+d}   vygl findings {dfind:+d}")
    if dmiss < 0 and dfind > 0:
        print(f"       cost: {dfind / max(1, -dmiss):.1f} new findings per recovered miss")
    # per-language movement, so a global gain that hides a per-language regression is visible
    print("\nper language (coverage%):")
    for lang in sorted(set(a_ := runs[-2]["langs"]) | set(runs[-1]["langs"])):
        pa = runs[-2]["langs"].get(lang, {}).get("coverage_pct")
        pb = runs[-1]["langs"].get(lang, {}).get("coverage_pct")
        if pa is None or pb is None:
            continue
        flag = "  <== REGRESSION" if pb < pa - 0.05 else ""
        print(f"  {lang:<12}{pa:>7.1f}% -> {pb:>6.1f}%  ({pb - pa:+.1f}){flag}")
    return 0


def _git(d: str) -> str:
    try:
        p = subprocess.run(["git", "-C", d, "rev-parse", "--short", "HEAD"],
                           capture_output=True, text=True, timeout=15)
        return p.stdout.strip() or "?"
    except (OSError, subprocess.SubprocessError):
        return "?"


def write_md(run: dict, top: int, path: str) -> None:
    t = run["totals"]
    L = []
    L.append("# Organic recall-gap report (vygl vs semgrep-rules on real code)\n")
    L.append(f"Generated {run['generated']} · vygl on `opengrep {run['vygl_engine_version']}` · "
             f"oracle on `semgrep {run['oracle_engine_version']}` · "
             f"vygl `{run['vygl_commit']}` · oracle `{run['oracle_commit']}` · window ±{run['window']}\n")
    L.append(f"**Oracle security findings: {t['oracle_security_findings']} · "
             f"covered by vygl: {t['covered']} ({t['coverage_pct']}%) · "
             f"missed: {t['missed']} across {t['clusters']} oracle rules.**\n")
    L.append("> A miss is a *capability* gap, not a confirmed vulnerability: the oracle's own "
             "precision on this corpus is ~11%. Clusters are adjudicated downstream.\n")
    L.append("\n## Per language\n")
    L.append("| lang | oracle sec | exact | window | agnostic | missed | coverage | vygl total |")
    L.append("|---|--:|--:|--:|--:|--:|--:|--:|")
    for lang, s in sorted(run["langs"].items()):
        L.append(f"| {lang} | {s['oracle_security_findings']} | {s['exact']} | {s['window']} "
                 f"| {s['agnostic']} | {s['missed']} | {s['coverage_pct']}% | {s['vygl_findings']} |")
    L.append(f"\n## Top {top} missed clusters\n")
    for c in run["clusters"][:top]:
        cw = ",".join("CWE-%d" % n for n in c["cwe"]) or "-"
        L.append(f"- **[{c['priority']}] {c['lang']} {cw} `{c['oracle_rule'].split('.')[-1]}`** "
                 f"— {c['count']} findings / {c['files']} files / {len(c['corpora'])} corpora "
                 f"({c['category']}, {c['severity']})")
        for ex in c["examples"][:2]:
            rel = ex["path"].replace(NOISE + "/", "")
            L.append(f"  - `{rel}:{ex['line']}` — `{ex['snippet'][:120]}`")
    open(path, "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    sys.exit(main())
