#!/usr/bin/env python3
"""Score the findings+verdicts JSON against the OWASP Benchmark ground truth,
reproducing vygl-rules BENCHMARKS.md §5.

Per-testcase block is byte-faithful to vygl-rules/benchmark/score_e2e.py (same
ACCEPT sets, same RAW vs POST-VERIFIER logic). Adds a **per-finding** block —
the metric the doc's Table 2 (19%->27%) quotes but the committed vygl-rules
scorer never produced.

Usage: python -m pipeline.score_e2e <verdicts.json> [--gt <expectedresults.csv>]
"""
from __future__ import annotations

import collections
import json
import re
import sys

ACCEPT = {
    "crypto": {327, 326}, "hash": {328, 327}, "sqli": {89}, "cmdi": {78},
    "pathtraver": {22, 23, 36}, "ldapi": {90}, "xpathi": {643}, "weakrand": {330, 338},
    "securecookie": {614, 1004}, "trustbound": {501}, "xss": {79, 80, 116},
}


def cwe_ints(cwes):
    out = set()
    for c in cwes or []:
        m = re.search(r"(\d+)", str(c))
        if m:
            out.add(int(m.group(1)))
    return out


def load_gt(path):
    gt = {}
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        p = [x.strip() for x in line.split(",")]
        gt[p[0]] = (p[1], p[2].lower() == "true", int(p[3]))
    return gt


# ---------- per-testcase (identical to vygl-rules score_e2e.py) ----------
def per_testcase_cwes(findings, only_tp=False):
    d = collections.defaultdict(set)
    for f in findings:
        if only_tp and f.get("verdict") != "true_positive":
            continue
        name = re.sub(r"\.java$", "", f["file"])
        d[name] |= cwe_ints(f.get("cwes"))
    return d


def confusion(gt, detected):
    per = collections.defaultdict(collections.Counter)
    tot = collections.Counter()
    for name, (cat, real, cwe) in gt.items():
        flagged = bool(detected.get(name, set()) & ACCEPT.get(cat, {cwe}))
        k = ("TP" if flagged else "FN") if real else ("FP" if flagged else "TN")
        per[cat][k] += 1
        tot[k] += 1
    return per, tot


def metrics(c):
    tp, fp, fn, tn = c["TP"], c["FP"], c["FN"], c["TN"]
    rec = tp / (tp + fn) if tp + fn else 0
    prec = tp / (tp + fp) if tp + fp else 0
    fpr = fp / (fp + tn) if fp + tn else 0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
    return rec, prec, f1, fpr, rec - fpr


def show(title, gt, detected):
    per, tot = confusion(gt, detected)
    print(f"\n#### {title}")
    print(f"{'category':14}{'recall':>8}{'prec':>7}{'F1':>7}{'FPR':>7}{'Youden':>8}")
    for cat in sorted(per):
        r, p, f, fpr, y = metrics(per[cat])
        print(f"{cat:14}{r*100:>7.0f}%{p*100:>6.0f}%{f*100:>6.0f}%{fpr*100:>6.0f}%{y*100:>7.0f}%")
    r, p, f, fpr, y = metrics(tot)
    print(f"{'OVERALL':14}{r*100:>7.0f}%{p*100:>6.0f}%{f*100:>6.0f}%{fpr*100:>6.0f}%{y*100:>7.0f}%")
    print(f"  TP={tot['TP']} FP={tot['FP']} FN={tot['FN']} TN={tot['TN']}")
    return tot


# ---------- per-finding (NEW — closes the Table-2 repro gap) ----------
def per_finding_precision(findings, gt, only_tp=False):
    """A finding is a per-finding TP iff its testcase is real AND its CWE is in
    the category's accepted set. Everything else (off-class CWE, non-vulnerable
    testcase, unknown file) is a per-finding FP. Precision = TP/(TP+FP)."""
    tp = fp = 0
    for f in findings:
        if only_tp and f.get("verdict") != "true_positive":
            continue
        name = re.sub(r"\.java$", "", f["file"])
        g = gt.get(name)
        cws = cwe_ints(f.get("cwes"))
        if g and g[1] and (cws & ACCEPT.get(g[0], {g[2]})):
            tp += 1
        else:
            fp += 1
    total = tp + fp
    return tp, fp, (tp / total if total else 0.0)


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); return 1
    findings = json.load(open(a[0]))
    gt_path = a[a.index("--gt") + 1] if "--gt" in a else \
        "vendor/benchmark/expectedresults-1.2.csv"
    gt = load_gt(gt_path)

    vd = collections.Counter(f.get("verdict") or "unanalysed" for f in findings)
    print(f"findings: {len(findings)} | verdicts: {dict(vd)}")

    raw_det = per_testcase_cwes(findings, only_tp=False)
    tp_det = per_testcase_cwes(findings, only_tp=True)
    raw = show("RAW (ruleset only) — per-testcase", gt, raw_det)
    ver = show("POST-VERIFIER (true_positive only) — per-testcase", gt, tp_det)

    # verifier impact (per-testcase) — same as vygl-rules
    discarded = []
    for name, (cat, real, cwe) in gt.items():
        acc = ACCEPT.get(cat, {cwe})
        if real and (raw_det.get(name, set()) & acc) and not (tp_det.get(name, set()) & acc):
            discarded.append((name, cat))
    print("\n#### Verifier impact (per-testcase)")
    print(f"correctly-detected real bugs RAW found  : {raw['TP']}")
    print(f"...still surfaced after verifier         : {ver['TP']}")
    if raw['TP']:
        print(f"...DISCARDED by verifier (real bugs lost): {len(discarded)} "
              f"({len(discarded)/raw['TP']*100:.1f}% of RAW true positives)")
    print(f"false positives removed by verifier      : {raw['FP'] - ver['FP']} "
          f"(RAW FP {raw['FP']} -> {ver['FP']})")

    # NEW: per-finding precision (the Table-2 metric)
    rtp, rfp, rprec = per_finding_precision(findings, gt, only_tp=False)
    vtp, vfp, vprec = per_finding_precision(findings, gt, only_tp=True)
    print("\n#### Per-finding precision (every finding = a decision)")
    print(f"RAW           : {rtp} on-class TP / {rtp+rfp} findings = {rprec*100:.0f}% precision")
    print(f"POST-VERIFIER : {vtp} on-class TP / {vtp+vfp} surfaced = {vprec*100:.0f}% precision")
    tp_dropped = rtp - vtp
    print(f"verifier dropped {rtp+rfp-(vtp+vfp)} findings "
          f"({rfp-vfp} FP, {tp_dropped} on-class TP); "
          f"per-finding TP-discard rate {tp_dropped/rtp*100:.1f}%" if rtp else "")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
