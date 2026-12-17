#!/usr/bin/env python3
"""Emit the CVE-corpus findings that decide the confusion matrix, for LLM verification.

§11.4 of RECALL-LOOP.md scores the ruleset on a paired task: each CVE contributes one
positive sample (the file at the vulnerable commit) and one negative sample (the same
file after the maintainer's fix). The raw ruleset gets 65 TP / 66 FP there.

The recall-first bet is that an LLM verifier clears the FPs while keeping the TPs. That
claim has only ever been tested on OWASP Benchmark (synthetic) and on production
telemetry that was never adjudicated. This script extracts exactly the findings behind
those two columns so the verifier can be measured against ground truth instead:

    python scripts/cve_verify.py emit  --out out/cve_findings.json
    python -m pipeline.run verify --in out/cve_findings.json --out out/cve_verdicts.json
    python scripts/cve_verify.py score --verdicts out/cve_verdicts.json

Only right-CWE findings are extracted -- at the annotated region on the vulnerable side,
anywhere in the file on the fixed side -- because those are the ones the matrix counts.
Findings elsewhere in the vulnerable file are unadjudicated and stay out of both columns.
"""
from __future__ import annotations

import argparse
import glob
import importlib.util
import json
import os
import sys

import yaml

HARNESS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HARNESS)
RULES_REPO = os.path.expanduser("~/vygl-rules")

from scan.opengrep_scan import result_to_finding  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "sc", os.path.join(RULES_REPO, "benchmark", "score_cve.py"))
sc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sc)


def _cache_file(fp: str, path: str) -> str:
    return sc._cache_path(fp, "opengrep", path)


def cached(engine: str, config_root: str, fp: str, path: str) -> list[dict]:
    p = sc._cache_path(fp, engine, path)
    if not os.path.isfile(p):
        return []
    try:
        return json.load(open(p))
    except json.JSONDecodeError:
        return []


def emit(out_path: str, window: int) -> int:
    entries = []
    for g in sorted(glob.glob(os.path.join(
            RULES_REPO, "benchmark", "groundtruth", "cve", "*.yaml"))):
        d = yaml.safe_load(open(g)) or {}
        entries += [e for e in (d.get("entries") or []) if e.get("sast_detectable", True)]

    fp = sc.ruleset_fingerprint(os.path.join(RULES_REPO, "rules"))
    findings, n_missing = [], 0
    for e in entries:
        cw = sc.family(int(e["cwe"]))
        for side, commit in (("vuln", "vuln_commit"), ("fix", "fix_commit")):
            root = os.path.join(sc.CVE_ROOT, e["id"], side)
            for spec in e.get("files", []):
                rel = spec.get("fix_path", spec["path"]) if side == "fix" else spec["path"]
                lines = set(spec.get("lines") or [])
                path = os.path.join(root, rel)
                if not sc.lang_of(rel) or not os.path.isfile(path):
                    continue
                # an empty cached result means "scanned, found nothing" -- only a
                # missing cache FILE means the scan never ran
                if not os.path.isfile(_cache_file(fp, path)):
                    n_missing += 1
                    continue
                res = cached("opengrep", os.path.join(RULES_REPO, "rules"), fp, path)
                for r in res:
                    if not (sc.cwes_of(r) & cw):
                        continue
                    if side == "vuln" and not any(
                            abs(int((r.get("start") or {}).get("line", 0)) - ln) <= window
                            for ln in lines):
                        continue
                    f = result_to_finding(r, root)
                    f["_cve"] = e["id"]
                    f["_side"] = side
                    f["_class"] = e.get("class", "")
                    findings.append(f)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    json.dump(findings, open(out_path, "w"), indent=1)
    v = sum(1 for f in findings if f["_side"] == "vuln")
    print(f"{len(findings)} findings -> {out_path}  ({v} on vulnerable files, "
          f"{len(findings) - v} on fixed files)")
    if n_missing:
        print(f"  note: {n_missing} file(s) were never scanned; run score_cve.py first")
    return 0


def score(verdicts_path: str) -> int:
    """Confusion matrix before and after the verifier, over the SAME 168 samples.

    Denominators must be the full scorable corpus, not just the CVEs that produced a
    finding. An entry the ruleset missed entirely contributes no finding to verify and
    is a false negative either way; an entry the ruleset was silent on after the fix is
    a true negative either way. Scoring only the CVEs with findings would quietly shrink
    the denominator and make the before/after incomparable to §11.4.
    """
    rows = json.load(open(verdicts_path))
    by: dict[tuple[str, str], list[dict]] = {}
    for r in rows:
        v = r.get("ai_verification") or {}
        by.setdefault((r.get("_cve", ""), r.get("_side", "")), []).append(v)

    entries = []
    for g in sorted(glob.glob(os.path.join(
            RULES_REPO, "benchmark", "groundtruth", "cve", "*.yaml"))):
        d = yaml.safe_load(open(g)) or {}
        entries += [e for e in (d.get("entries") or []) if e.get("sast_detectable", True)]
    scorable = [e["id"] for e in entries]

    def kept(v: dict) -> bool:
        # Platform semantics: only an explicit false_positive is dropped. `uncertain`
        # survives -- the recall-preserving choice, and what the deployment does.
        return str(v.get("verdict") or "").lower() != "false_positive"

    raw = {"TP": 0, "FN": 0, "FP": 0, "TN": 0}
    ver = {"TP": 0, "FN": 0, "FP": 0, "TN": 0}
    cleared = lost = 0
    for cid in scorable:
        v_f, f_f = by.get((cid, "vuln"), []), by.get((cid, "fix"), [])
        v_raw, f_raw = bool(v_f), bool(f_f)
        v_ver, f_ver = any(kept(x) for x in v_f), any(kept(x) for x in f_f)
        raw["TP" if v_raw else "FN"] += 1
        raw["FP" if f_raw else "TN"] += 1
        ver["TP" if v_ver else "FN"] += 1
        ver["FP" if f_ver else "TN"] += 1
        if f_raw and not f_ver:
            cleared += 1
        if v_raw and not v_ver:
            lost += 1

    def show(tag, c):
        prec = c["TP"] / (c["TP"] + c["FP"]) if c["TP"] + c["FP"] else 0.0
        rec = c["TP"] / (c["TP"] + c["FN"]) if c["TP"] + c["FN"] else 0.0
        f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
        print(f"  {tag:<16} TP {c['TP']:>3}  FN {c['FN']:>3}  FP {c['FP']:>3}  TN {c['TN']:>3}   "
              f"recall {100*rec:>5.1f}%  precision {100*prec:>5.1f}%  F1 {100*f1:>5.1f}%")

    vd = [x for xs in by.values() for x in xs]
    import collections as _c
    dist = _c.Counter(str(x.get("verdict")) for x in vd)
    print(f"\n{len(scorable)} scorable CVEs · {len(rows)} findings verified · "
          f"verdicts {dict(dist)}")
    show("raw ruleset", raw)
    show("+ verifier", ver)
    print(f"\n  CVEs whose post-fix false positive was cleared: {cleared}")
    print(f"  CVEs whose real detection was lost:             {lost}")
    return 0


POLICIES = {
    "raw (verifier off)":            lambda v: True,
    "drop any false_positive":       lambda v: str(v.get("verdict", "")).lower() != "false_positive",
    "drop FP unless low conf":       lambda v: not (str(v.get("verdict", "")).lower() == "false_positive"
                                                   and str(v.get("confidence", "")).lower() in ("high", "medium")),
    "drop only high-conf FP":        lambda v: not (str(v.get("verdict", "")).lower() == "false_positive"
                                                   and str(v.get("confidence", "")).lower() == "high"),
}


def policies(verdicts_path: str, label: str) -> int:
    """Sweep discard policies over one verdict set.

    The deployed platform discards on ANY false_positive verdict. That throws away the
    model's own confidence signal, and the confidence signal turns out to carry most of
    the information about whether the verdict is trustworthy -- so the sweep is run as a
    policy layer on the same verdicts rather than as a separate model call.
    """
    rows = json.load(open(verdicts_path))
    by: dict[tuple[str, str], list[dict]] = {}
    for r in rows:
        by.setdefault((r.get("_cve", ""), r.get("_side", "")), []).append(
            r.get("ai_verification") or {})
    ids = []
    for g in sorted(glob.glob(os.path.join(
            RULES_REPO, "benchmark", "groundtruth", "cve", "*.yaml"))):
        d = yaml.safe_load(open(g)) or {}
        ids += [e["id"] for e in (d.get("entries") or [])
                if e.get("sast_detectable", True)]

    import collections
    dist = collections.Counter(
        f"{x.get('verdict')}/{x.get('confidence')}"
        for xs in by.values() for x in xs)
    print(f"\n=== {label} — {len(rows)} findings, {len(ids)} scorable CVEs ===")
    print("  verdict/confidence:", dict(dist.most_common(8)))
    print(f"  {'policy':<28}{'TP':>4}{'FN':>5}{'FP':>5}{'TN':>5}  "
          f"{'recall':>8}{'prec':>8}{'F1':>8}")
    for name, keep in POLICIES.items():
        c = {"TP": 0, "FN": 0, "FP": 0, "TN": 0}
        for cid in ids:
            v = any(keep(x) for x in by.get((cid, "vuln"), []))
            f = any(keep(x) for x in by.get((cid, "fix"), []))
            c["TP" if v else "FN"] += 1
            c["FP" if f else "TN"] += 1
        pr = c["TP"] / (c["TP"] + c["FP"]) if c["TP"] + c["FP"] else 0.0
        rc = c["TP"] / (c["TP"] + c["FN"]) if c["TP"] + c["FN"] else 0.0
        f1 = 2 * pr * rc / (pr + rc) if pr + rc else 0.0
        print(f"  {name:<28}{c['TP']:>4}{c['FN']:>5}{c['FP']:>5}{c['TN']:>5}  "
              f"{100*rc:>7.1f}%{100*pr:>7.1f}%{100*f1:>7.1f}%")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("emit"); e.add_argument("--out", required=True)
    e.add_argument("--window", type=int, default=3)
    s = sub.add_parser("score"); s.add_argument("--verdicts", required=True)
    pol = sub.add_parser("policies"); pol.add_argument("--verdicts", required=True)
    pol.add_argument("--label", default="run")
    a = ap.parse_args()
    if a.cmd == "emit":
        return emit(a.out, a.window)
    if a.cmd == "policies":
        return policies(a.verdicts, a.label)
    return score(a.verdicts)


if __name__ == "__main__":
    sys.exit(main())
