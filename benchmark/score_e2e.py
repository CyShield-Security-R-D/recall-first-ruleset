#!/usr/bin/env python3
"""End-to-end (rules + LLM verifier) scoring on the OWASP Benchmark, per-testcase
against ground truth. Answers reviewer points 1, 2, 6.

Input: a JSON array of findings pulled from the Vigil API for the BenchmarkJava
project, each: {file, cwes:[int|str], verdict: true_positive|false_positive|
uncertain|null, sev, status}. `verdict==null` => unanalysed (verifier never ran).

Two finding-sets are scored against the SAME per-testcase ground truth:
  RAW            = every finding (what the ruleset alone reports)
  POST-VERIFIER  = only findings the verifier marked true_positive (what a dev sees)

A testcase counts as DETECTED for its category iff some finding on that file
carries a CWE in the category's accepted set (identical join to score.py owasp,
so a "confirmed" finding on a non-vulnerable testcase or wrong CWE is NOT a TP).

Usage: python score_e2e.py <findings.json> [--gt vendor/benchmark/expectedresults-1.2.csv]
"""
from __future__ import annotations
import collections, json, re, sys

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


def per_testcase_cwes(findings, only_tp=False):
    """file-basename(no .java) -> set(cwe ints) over the chosen finding subset."""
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


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); return 1
    findings = json.load(open(a[0]))
    gt_path = a[a.index("--gt") + 1] if "--gt" in a else \
        "vendor/benchmark/expectedresults-1.2.csv"
    gt = load_gt(gt_path)

    # verdict / severity coverage
    vd = collections.Counter(f.get("verdict") or "unanalysed" for f in findings)
    print(f"findings: {len(findings)} | verdicts: {dict(vd)}")

    raw_det = per_testcase_cwes(findings, only_tp=False)
    tp_det = per_testcase_cwes(findings, only_tp=True)
    raw = show("RAW (ruleset only)", gt, raw_det)
    ver = show("POST-VERIFIER (true_positive only)", gt, tp_det)

    # Verifier false-negative: testcases the RAW scan correctly detected
    # (real + matching CWE) that the verifier then dropped from the dev's view.
    discarded = []
    for name, (cat, real, cwe) in gt.items():
        acc = ACCEPT.get(cat, {cwe})
        if real and (raw_det.get(name, set()) & acc) and not (tp_det.get(name, set()) & acc):
            discarded.append((name, cat))
    print(f"\n#### Verifier impact")
    print(f"correctly-detected real bugs RAW found  : {raw['TP']}")
    print(f"...still surfaced after verifier         : {ver['TP']}")
    print(f"...DISCARDED by verifier (real bugs lost): {len(discarded)} "
          f"({len(discarded)/raw['TP']*100:.1f}% of RAW true positives)")
    by_cat = collections.Counter(c for _, c in discarded)
    if by_cat:
        print("   lost by category:", dict(by_cat))
    print(f"false positives removed by verifier      : {raw['FP'] - ver['FP']} "
          f"(RAW FP {raw['FP']} -> {ver['FP']})")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
