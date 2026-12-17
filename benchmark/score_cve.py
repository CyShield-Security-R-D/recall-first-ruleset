#!/usr/bin/env python3
"""Score a SAST ruleset against real CVEs in real projects (scorer v2).

Each ground-truth entry pins the vulnerable commit (parent of the fix) and the
fix. Two measurements per CVE, kept separate:

    detection        does a right-family finding touch the annotated lines at the
                     vulnerable commit?
    discrimination   among detections: does a detecting rule stop firing at the
                     corresponding site of the fixed file?

What v2 guarantees, and v1 (benchmark/score_cve_v1.py, kept for reproducing
historical numbers) did not: failed/partial/missing scans and unverified
acquisitions are *unresolved*, never negatives; the fixed-side check looks at the
image of the defect site rather than the whole file; every unresolved or excluded
case is listed; and each run is written to a directory from which the score can be
replayed without the corpus or an engine. Method: docs/eval/CVE-SCORING.md.

    python benchmark/score_cve.py                           # vygl-rules on opengrep
    python benchmark/score_cve.py --compare                 # + semgrep-rules on semgrep
    python benchmark/score_cve.py --strict                  # fail on incomplete evidence
    python benchmark/score_cve.py --replay benchmark/runs/<run>   # re-decide a stored run
"""
from __future__ import annotations

import argparse
import datetime as _dt
import gzip
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)

from vygl_rules import __version__ as PKG_VERSION  # noqa: E402
from vygl_rules import engine as E  # noqa: E402
from vygl_rules.eval import cve  # noqa: E402
from vygl_rules.hashing import sha256_file  # noqa: E402

RULES = os.path.join(REPO, "rules")
ORACLE = os.path.join(REPO, "vendor", "semgrep-rules")
CVE_ROOT = os.path.join(REPO, "vendor", "cve")
CACHE = os.path.join(REPO, "benchmark", "corpora", "scan-cache")
RUNS = os.path.join(REPO, "benchmark", "runs")


def _git_head() -> dict:
    def g(*a):
        try:
            return subprocess.run(["git", "-C", REPO] + list(a), capture_output=True,
                                  text=True, timeout=30).stdout
        except (OSError, subprocess.SubprocessError):
            return ""
    # porcelain lines are "XY path": never strip the output as a whole, or the first
    # line's leading status blank is lost and its path loses a character
    return {"commit": g("rev-parse", "HEAD").strip(),
            "dirty_paths": [ln[3:] for ln in g("status", "--porcelain").splitlines()
                            if len(ln) > 3][:200]}


def _pct(x):
    return "n/a" if x is None else f"{100 * x:.1f}%"


def render(name: str, summ: dict, unresolved: list[dict], width: int = 40) -> str:
    c, r, d = summ["counts"], summ["rates"], summ["detection"]
    di, cm = summ["discrimination"], summ["confusion_site_level"]
    L = [f"\n{name}",
         f"  cases: total {c['total']} · eligible {c['eligible']} · out of scope "
         f"{c['out_of_scope']}",
         f"  detection:      detected {d.get('detected', 0)} · not detected "
         f"{d.get('not_detected', 0)} · unresolved {d.get('unresolved', 0)}"
         f"   -> recall {_pct(r['detection_recall'])} of eligible",
         f"  discrimination: discriminated {di.get('discriminated', 0)} · persisted "
         f"{di.get('persisted', 0)} · unresolved {di.get('unresolved', 0)} · site removed "
         f"{di.get('site_removed', 0)}   -> {_pct(r['discrimination_recall'])} of eligible",
         f"  site-level confusion: TP {cm['TP']} FN {cm['FN']} (unresolved "
         f"{cm['positives_unresolved']}) · FP {cm['FP']} TN {cm['TN']} (unresolved "
         f"{cm['negatives_unresolved']}, removed {cm['negatives_removed']})",
         f"    precision {_pct(cm['precision'])}  recall {_pct(cm['recall'])}  "
         f"F1 {_pct(cm['f1'])}  · cases with right-family findings elsewhere in the "
         f"fixed file (unadjudicated): {cm['fix_same_family_elsewhere_cases']}",
         f"  legacy-comparable caught (discriminated + site removed): "
         f"{_pct(r['legacy_comparable_caught'])}; usage-weighted discrimination "
         f"{_pct(r['usage_weighted_discrimination'])}",
         "  by ecosystem (n / detected / discriminated / unresolved):"]
    for eco, v in sorted(summ["by"]["eco"].items(), key=lambda kv: -kv[1].get("n", 0)):
        L.append(f"    {eco:<12}{v.get('n', 0):>4} {v.get('detected', 0):>4} "
                 f"{v.get('disc_discriminated', 0):>4} {v.get('unresolved', 0):>4}")
    L.append("  by class (n / detected / discriminated / unresolved):")
    for cls, v in sorted(summ["by"]["class"].items(), key=lambda kv: -kv[1].get("n", 0)):
        L.append(f"    {cls:<26}{v.get('n', 0):>4} {v.get('detected', 0):>4} "
                 f"{v.get('disc_discriminated', 0):>4} {v.get('unresolved', 0):>4}")
    if unresolved:
        L.append(f"  unresolved / excluded ({len(unresolved)}):")
        for u in unresolved:
            L.append(f"    {u['id']:<20} {u['what']:<30} {u['why'][:160]}")
    return "\n".join(L)


def write_run(run_dir: str, meta: dict, sides: dict) -> None:
    os.makedirs(run_dir, exist_ok=True)
    with open(os.path.join(run_dir, "run.json"), "w") as f:
        json.dump(meta, f, indent=1, sort_keys=True)
    summary = {}
    for name, (cases, outcomes, summ, unresolved, strict) in sides.items():
        with gzip.open(os.path.join(run_dir, f"evidence.{name}.jsonl.gz"), "wt") as f:
            for c in cases:
                f.write(json.dumps(c, sort_keys=True) + "\n")
        with open(os.path.join(run_dir, f"outcomes.{name}.jsonl"), "w") as f:
            for o in outcomes:
                slim_o = {k: v for k, v in o.items() if k != "sites"}
                f.write(json.dumps(slim_o, sort_keys=True) + "\n")
        summary[name] = {"summary": summ, "unresolved": unresolved,
                         "incomplete_required": strict}
    with open(os.path.join(run_dir, "summary.json"), "w") as f:
        json.dump(summary, f, indent=1, sort_keys=True)


def replay(run_dir: str, window: int | None) -> int:
    meta = json.load(open(os.path.join(run_dir, "run.json")))
    stored = json.load(open(os.path.join(run_dir, "summary.json")))
    cfg_d = dict(meta["score_config"])
    if window is not None:
        cfg_d["window"] = window
    rc = 0
    for name in meta["sides"]:
        cfg = cve.ScoreConfig(**{**cfg_d, **meta["sides"][name]["score_overrides"]})
        with gzip.open(os.path.join(run_dir, f"evidence.{name}.jsonl.gz"), "rt") as f:
            cases = [json.loads(line) for line in f]
        outcomes = [cve.decide(c, cfg) for c in cases]
        summ = cve.summarize(cases, outcomes)
        unresolved = cve.unresolved_listing(outcomes)
        print(render(f"{name} (replayed from {os.path.relpath(run_dir)})", summ, unresolved))
        same = summ == stored[name]["summary"]
        semantic = cfg.digest() == meta["sides"][name]["score_digest"]
        print(f"  replay: scorer digest {'matches' if semantic else 'DIFFERS from'} the run; "
              f"summary {'identical' if same else 'DIFFERS'}")
        if semantic and not same:
            rc = 1
    return rc


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("groundtruth", nargs="*", default=None)
    ap.add_argument("--window", type=int, default=None)
    ap.add_argument("--vygl-engine", default="opengrep")
    ap.add_argument("--oracle-engine", default="semgrep")
    ap.add_argument("--compare", action="store_true", help="also score semgrep-rules")
    ap.add_argument("--ablate-audit", action="store_true",
                    help="also score vygl with -audit companion rules dropped")
    ap.add_argument("--strict", action="store_true",
                    help="exit 2 if any required scan or acquisition is incomplete")
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--rule-timeout", type=int, default=30)
    ap.add_argument("--max-target-bytes", type=int, default=1_000_000)
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--run-dir", default=None, help="where to write the run record")
    ap.add_argument("--label", default="cve")
    ap.add_argument("--replay", default=None, metavar="RUN_DIR")
    ap.add_argument("--worklist", default=None, help="write a per-miss worklist (markdown)")
    args = ap.parse_args()

    if args.replay:
        return replay(args.replay, args.window)

    gt_files = args.groundtruth or cve.default_groundtruth(REPO)
    entries = cve.load_groundtruth(gt_files)
    issues = cve.groundtruth_issues(entries)
    cfg = cve.ScoreConfig(window=args.window if args.window is not None else 3)
    elig = [e for e in entries if e.get("sast_detectable", True)]
    print(f"corpus: {len(entries)} CVEs, {len(elig)} marked SAST-detectable "
          f"({len(entries) - len(elig)} recorded but out of scope); "
          f"{len(issues)} ground-truth issue(s)")
    cache = E.ScanCache(None if args.no_cache else CACHE)
    opts = E.ScanOptions(rule_timeout=args.rule_timeout,
                         max_target_bytes=args.max_target_bytes)

    plan = [("vygl", args.vygl_engine, RULES, {})]
    if args.ablate_audit:
        plan.append(("vygl-no-audit", args.vygl_engine, RULES, {"drop_audit": True}))
    if args.compare:
        plan.append(("semgrep-rules", args.oracle_engine, ORACLE, {"security_only": True}))

    sides_out, meta_sides, rc = {}, {}, 0
    scanned: dict[tuple, tuple] = {}
    for name, eng_name, root, overrides in plan:
        eng = E.identify_engine(eng_name)
        side = cve.Side(name, eng, root, opts)
        scfg = cve.ScoreConfig(**{**cfg.__dict__, **overrides})
        k = (eng.path, root)
        if k not in scanned:
            recs = cve.scan_corpus(entries, side, CVE_ROOT, cache, args.timeout,
                                   progress=lambda m: print(f"   {m}", file=sys.stderr))
            scanned[k] = (recs, cve.collect_evidence(entries, recs, CVE_ROOT))
        recs, cases = scanned[k]
        outcomes = [cve.decide(c, scfg) for c in cases]
        summ = cve.summarize(cases, outcomes)
        unresolved = cve.unresolved_listing(outcomes)
        strict = cve.incomplete_required(cases)
        sides_out[name] = (cases, outcomes, summ, unresolved, strict)
        langs = sorted({s["lang"] for cs in cases for s in cs["sites"] if s["lang"]})
        meta_sides[name] = {
            "engine": eng.as_dict(), "options": opts.key(), "config_root":
                os.path.relpath(root, REPO),
            "configs": {lang: E.ConfigSet.from_paths([os.path.join(root, lang)]).sha256
                        for lang in langs if os.path.isdir(os.path.join(root, lang))},
            "score_overrides": overrides, "score_digest": scfg.digest(),
            "scan_status": E.status_counts(recs.values()),
            "unloadable_rules": cve.config_health(recs),
        }
        print(render(name, summ, unresolved))
        print(f"  scan states over {len(recs)} targets: {meta_sides[name]['scan_status']}")
        for cfg_path, ids in meta_sides[name]["unloadable_rules"].items():
            print(f"  ! {len(ids)} rule(s) in {os.path.relpath(cfg_path, REPO)} did not load on "
                  f"{eng.name} {eng.version} (dropped, as in production --no-strict)")
        if strict:
            print(f"  incomplete required evidence: {len(strict)} site-side(s)")
            for row in strict[:50]:
                print(f"    {row['id']:<20} {row['side']:<5} {row['path'][:60]} "
                      f"{row['problem'][:80]}")
            if args.strict:
                rc = 2

    stamp = _dt.datetime.now(_dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_dir = args.run_dir or os.path.join(RUNS, f"{stamp}-{args.label}")
    meta = {"schema": "vygl.cve-run/1", "created": stamp, "package_version": PKG_VERSION,
            "scorer": cve.SCORER_VERSION, "score_config": cfg.__dict__,
            "score_identity": cfg.identity(), "repo": _git_head(),
            "groundtruth": {os.path.relpath(p, REPO): sha256_file(p) for p in gt_files},
            "groundtruth_issues": issues, "sides": meta_sides,
            "strict": bool(args.strict), "exit_code": rc}
    write_run(run_dir, meta, sides_out)
    print(f"\nrun record -> {os.path.relpath(run_dir, REPO)}")
    if args.worklist:
        write_worklist(sides_out["vygl"][1], args.worklist)
        print(f"worklist -> {args.worklist}")
    if rc:
        print("strict: required evidence incomplete -- see the list above", file=sys.stderr)
    return rc


def write_worklist(outcomes: list[dict], path: str) -> None:
    """Group vygl's non-discriminated eligible cases by (ecosystem, class)."""
    import collections
    groups = collections.defaultdict(list)
    for o in outcomes:
        if o["eligible"] and o["discrimination"] != "discriminated":
            groups[(o["eco"], o["class"])].append(o)
    L = ["# CVE miss worklist (scorer v2)\n",
         "Every eligible CVE whose detection is not a discriminating one. `state` is "
         "detection/discrimination; unresolved cases need evidence work, not rule work.\n"]
    for (eco, cls), os_ in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        L.append(f"\n## {eco} · {cls} — {len(os_)}\n")
        for o in os_:
            L.append(f"- **{o['id']}** (CWE-{o['cwe']}) — {o['detection']}/"
                     f"{o['discrimination']}: {'; '.join(o['detection_reasons'])[:200]}")
    with open(path, "w") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    sys.exit(main())
