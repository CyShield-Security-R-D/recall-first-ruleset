#!/usr/bin/env python3
"""Score vygl-rules (vs Semgrep) on held-out vulnerable corpora. See docs/BENCHMARKS.md.

Two modes:

  # OWASP Benchmark (per-line ground truth -> precision/recall/F1/Youden per CWE category)
  python benchmark/score.py owasp <findings.json> [--gt vendor/benchmark/expectedresults-1.2.csv]

  # DVWA per-variant recall/precision (low/med/high = vulnerable, impossible = secure)
  python benchmark/score.py dvwa <findings.json> [vendor/dvwa]

  # Per-vulnerability recall against a documented-catalog ground-truth YAML (DSVW, NodeGoat, ...)
  python benchmark/score.py vulns benchmark/groundtruth/<app>.yaml <findings.json>

  # Raw coverage diff (distinct CWE classes / finding counts) — exploratory only, NOT a recall metric
  python benchmark/score.py coverage <vygl_findings.json> <semgrep_findings.json>

Produce <findings.json> with the pip semgrep (it reads the repo mount; the snap build cannot):
  ~/sgvenv/bin/semgrep scan --json --metrics off --no-git-ignore \
      --config rules/java vendor/benchmark/src/main/java/org/owasp/benchmark/testcode > /tmp/j.json
"""
from __future__ import annotations
import collections, json, os, re, sys

# OWASP Benchmark category -> accepted CWE ids (applied identically to every tool, for fairness)
ACCEPT = {
    "crypto": {327, 326}, "hash": {328, 327}, "sqli": {89}, "cmdi": {78},
    "pathtraver": {22, 23, 36}, "ldapi": {90}, "xpathi": {643}, "weakrand": {330, 338},
    "securecookie": {614, 1004}, "trustbound": {501}, "xss": {79, 80, 116},
}


def finding_cwes(path):
    """findings.json (semgrep --json) -> {basename-without-ext: set(cwe ints)}."""
    det = collections.defaultdict(set)
    for r in json.load(open(path))["results"]:
        name = os.path.splitext(os.path.basename(r["path"]))[0]
        cw = (r.get("extra", {}).get("metadata", {}) or {}).get("cwe")
        for c in (cw if isinstance(cw, list) else [cw] if cw else []):
            m = re.search(r"CWE-(\d+)", str(c))
            if m:
                det[name].add(int(m.group(1)))
    return det


def all_cwes(path):
    s = set()
    for cwes in finding_cwes(path).values():
        s |= cwes
    return s, sum(1 for _ in json.load(open(path))["results"])


def score_owasp(findings, gt_csv):
    gt = {}
    for line in open(gt_csv):
        if line.startswith("#") or not line.strip():
            continue
        n, cat, real, cwe = line.strip().split(",")[:4]
        gt[n] = (cat, real.strip().lower() == "true", int(cwe))
    det = finding_cwes(findings)
    per = collections.defaultdict(collections.Counter)
    tot = collections.Counter()
    for n, (cat, real, cwe) in gt.items():
        flagged = bool(det.get(n, set()) & ACCEPT.get(cat, {cwe}))
        k = ("TP" if flagged else "FN") if real else ("FP" if flagged else "TN")
        per[cat][k] += 1
        tot[k] += 1

    def m(c):
        tp, fp, fn, tn = c["TP"], c["FP"], c["FN"], c["TN"]
        rec = tp / (tp + fn) if tp + fn else 0
        prec = tp / (tp + fp) if tp + fp else 0
        fpr = fp / (fp + tn) if fp + tn else 0
        f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
        return rec, prec, f1, fpr, rec - fpr

    print(f"{'category':14}{'recall':>8}{'prec':>7}{'F1':>7}{'FPR':>7}{'Youden':>8}")
    for cat in sorted(per):
        r, p, f, fpr, y = m(per[cat])
        print(f"{cat:14}{r*100:>7.0f}%{p*100:>6.0f}%{f*100:>6.0f}%{fpr*100:>6.0f}%{y*100:>7.0f}%")
    r, p, f, fpr, y = m(tot)
    print(f"{'OVERALL':14}{r*100:>7.0f}%{p*100:>6.0f}%{f*100:>6.0f}%{fpr*100:>6.0f}%{y*100:>7.0f}%")
    print(f"  TP={tot['TP']} FP={tot['FP']} FN={tot['FN']} TN={tot['TN']}")


def score_coverage(vygl, semgrep):
    vc, vn = all_cwes(vygl)
    sc, sn = all_cwes(semgrep)
    print(f"vygl:    {vn} findings, {len(vc)} distinct CWE classes: {sorted(vc)}")
    print(f"semgrep: {sn} findings, {len(sc)} distinct CWE classes: {sorted(sc)}")
    print(f"only vygl:    {sorted(vc - sc)}")
    print(f"only semgrep: {sorted(sc - vc)}")


# DVWA module -> expected CWE(s). SAST-detectable injection-class modules only;
# each module ships low/medium/high (vulnerable) + impossible (secure) source variants,
# giving real per-vulnerability ground truth (recall + false-positive rate).
DVWA_MAP = {
    "sqli": {89}, "sqli_blind": {89}, "exec": {78}, "xss_r": {79}, "xss_s": {79},
    "xss_d": {79}, "fi": {98, 22, 73}, "open_redirect": {601},
}
DVWA_VULN = {"low", "medium", "high"}


def score_dvwa(findings, dvwa_dir="vendor/dvwa"):
    """Per-variant recall/precision: vulnerable low/med/high must fire (CWE-specific);
    secure `impossible` must not."""
    det = collections.defaultdict(set)
    for r in json.load(open(findings))["results"]:
        m = re.search(r"vulnerabilities/(\w+)/source/(low|medium|high|impossible)\.php$", r["path"])
        if not m:
            continue
        cw = (r.get("extra", {}).get("metadata", {}) or {}).get("cwe")
        for c in (cw if isinstance(cw, list) else [cw] if cw else []):
            mm = re.search(r"CWE-(\d+)", str(c))
            if mm:
                det[(m.group(1), m.group(2))].add(int(mm.group(1)))
    tp = fn = fp = tn = 0
    print(f"{'module':14}{'recall':>10}{'FP on secure':>15}")
    for mod, cwes in DVWA_MAP.items():
        src = os.path.join(dvwa_dir, "vulnerabilities", mod, "source")
        if not os.path.isdir(src):
            continue
        mtp = mfn = sec_fp = 0
        for var in ["low", "medium", "high", "impossible"]:
            f = os.path.join(src, var + ".php")
            if not os.path.isfile(f):
                continue
            flagged = bool(det.get((mod, var), set()) & cwes)
            if var in DVWA_VULN:
                if flagged: tp += 1; mtp += 1
                else: fn += 1; mfn += 1
            else:
                if flagged: fp += 1; sec_fp += 1
                else: tn += 1
        print(f"{mod:14}{f'{mtp}/{mtp+mfn}':>10}{('yes' if sec_fp else 'no'):>15}")
    rec = tp / (tp + fn) if tp + fn else 0
    prec = tp / (tp + fp) if tp + fp else 0
    fpr = fp / (fp + tn) if fp + tn else 0
    print(f"OVERALL  recall {tp}/{tp+fn}={rec*100:.0f}%  "
          f"precision {tp}/{tp+fp}={prec*100:.0f}%  FP-rate {fp}/{fp+tn}={fpr*100:.0f}%")


def score_vulns(gt_yaml, findings):
    """Per-vulnerability recall against a hand-curated ground-truth YAML
    ({file, window, vulns:[{name,line,cwe:[...],file?}]}). A vuln is detected if a
    finding with one of its CWEs lands within `window` lines of its sink line."""
    import yaml
    gt = yaml.safe_load(open(gt_yaml))
    top_file, W = gt.get("file", ""), gt.get("window", 4)
    fnds = []
    for r in json.load(open(findings))["results"]:
        cw = (r.get("extra", {}).get("metadata", {}) or {}).get("cwe")
        cwes = {int(m.group(1)) for c in (cw if isinstance(cw, list) else [cw] if cw else [])
                for m in [re.search(r"CWE-(\d+)", str(c))] if m}
        fnds.append((r["path"], r["start"]["line"], cwes))
    det = 0
    print(f"{'vuln':24}{'detected':>9}")
    for v in gt["vulns"]:
        # Per-vuln window override: two distinct sinks on adjacent lines that
        # share a CWE (e.g. two hardcoded secrets) must set window: 0 so one
        # finding can't credit both — otherwise the loose default window
        # double-counts a single detection (see docs/BENCHMARKS.md).
        acc, ln, vf, w = set(v["cwe"]), v["line"], v.get("file", top_file), v.get("window", W)
        hit = any(vf in p and abs(l - ln) <= w and (cs & acc) for p, l, cs in fnds)
        det += 1 if hit else 0
        print(f"{v['name']:24}{'YES' if hit else 'no':>9}")
    total = len(gt["vulns"])
    print(f"RECALL {det}/{total} = {det/total*100:.0f}%")
    return det, total


def main():
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "vulns":
        score_vulns(a[1], a[2]); return 0
    if len(a) >= 2 and a[0] == "owasp":
        gt = "vendor/benchmark/expectedresults-1.2.csv"
        if "--gt" in a:
            gt = a[a.index("--gt") + 1]
        return score_owasp(a[1], gt)
    if len(a) == 3 and a[0] == "coverage":
        return score_coverage(a[1], a[2])
    if len(a) >= 2 and a[0] == "dvwa":
        return score_dvwa(a[1], a[2] if len(a) > 2 else "vendor/dvwa")
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main() or 0)
