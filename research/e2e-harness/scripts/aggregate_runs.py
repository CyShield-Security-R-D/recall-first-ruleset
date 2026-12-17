#!/usr/bin/env python3
"""Aggregate N verify runs into the §5 tables with mean ± spread.

For each per-fingerprint checkpoint (verdicts_runK.jsonl) it expands to one row
per finding, then reuses `pipeline.score_e2e`'s scoring (byte-identical to
vygl-rules) to compute per-testcase RAW / POST-VERIFIER metrics and the
per-finding precision. RAW is verdict-independent (identical across runs); the
POST-VERIFIER and per-finding-post numbers vary with the LLM, so we report
mean and min–max across runs — never a single fixed number (RESULTS.md caveat).

Usage: python -m scripts.aggregate_runs --findings out/findings.json \
           --gt vendor/benchmark/expectedresults-1.2.csv \
           out/verdicts_run1.jsonl out/verdicts_run2.jsonl out/verdicts_run3.jsonl
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os

from pipeline.score_e2e import (
    ACCEPT, confusion, cwe_ints, load_gt, metrics, per_finding_precision,
    per_testcase_cwes,
)


def fingerprint(f: dict) -> str:
    norm = " ".join((f.get("snippet") or "").split())
    key = f"{f.get('scan_type')}|{f.get('rule_id_external')}|{f.get('file_path')}|{f.get('start_line')}|{norm}"
    return hashlib.sha256(key.encode()).hexdigest()


def rows_for_run(findings, ckpt):
    vbf = {}
    for line in open(ckpt):
        line = line.strip()
        if line:
            r = json.loads(line)
            vbf[r["fp"]] = r.get("verdict")
    rows, missing, errs = [], 0, 0
    for f in findings:
        fp = fingerprint(f)
        v = vbf.get(fp)
        if fp not in vbf:
            missing += 1
        if v is None and fp in vbf:
            errs += 1
        rows.append({"file": os.path.basename(f.get("file_path") or ""),
                     "cwes": f.get("cwes") or [], "verdict": v})
    return rows, missing, errs, len(vbf)


def fmt(vals):
    if len(vals) == 1:
        return f"{vals[0]*100:.0f}%"
    return f"{sum(vals)/len(vals)*100:.0f}% ({min(vals)*100:.0f}–{max(vals)*100:.0f})"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--findings", required=True)
    ap.add_argument("--gt", required=True)
    ap.add_argument("ckpts", nargs="+")
    args = ap.parse_args()

    gt = load_gt(args.gt)
    findings = json.load(open(args.findings))

    raw_over = None
    post_over = {"recall": [], "prec": [], "f1": [], "fpr": [], "youden": []}
    pf_raw = None
    pf_post = {"prec": [], "tp": [], "surfaced": []}
    disc_rates = []
    fp_removed = []
    per_run_meta = []

    for ck in args.ckpts:
        rows, missing, errs, nuniq = rows_for_run(findings, ck)
        per_run_meta.append((os.path.basename(ck), nuniq, missing, errs))

        raw_det = per_testcase_cwes(rows, only_tp=False)
        tp_det = per_testcase_cwes(rows, only_tp=True)
        _, raw_tot = confusion(gt, raw_det)
        _, post_tot = confusion(gt, tp_det)
        if raw_over is None:
            raw_over = metrics(raw_tot)  # identical every run
            rraw = raw_tot
        pr = metrics(post_tot)
        post_over["recall"].append(pr[0]); post_over["prec"].append(pr[1])
        post_over["f1"].append(pr[2]); post_over["fpr"].append(pr[3]); post_over["youden"].append(pr[4])

        # verifier impact
        discarded = 0
        for name, (cat, real, cwe) in gt.items():
            acc = ACCEPT.get(cat, {cwe})
            if real and (raw_det.get(name, set()) & acc) and not (tp_det.get(name, set()) & acc):
                discarded += 1
        if rraw["TP"]:
            disc_rates.append(discarded / rraw["TP"])
        fp_removed.append(rraw["FP"] - post_tot["FP"])

        rtp, rfp, rprec = per_finding_precision(rows, gt, only_tp=False)
        vtp, vfp, vprec = per_finding_precision(rows, gt, only_tp=True)
        if pf_raw is None:
            pf_raw = (rtp, rfp, rprec)
        pf_post["prec"].append(vprec); pf_post["tp"].append(vtp); pf_post["surfaced"].append(vtp + vfp)

    n = len(args.ckpts)
    print(f"\n=== Aggregate over N={n} run(s) ===")
    for name, nu, mi, er in per_run_meta:
        print(f"  {name}: unique_verdicts={nu} findings_without_verdict={mi} error_verdicts={er}")

    print("\n#### Per-testcase OVERALL")
    print(f"RAW           : recall {raw_over[0]*100:.0f}%  prec {raw_over[1]*100:.0f}%  "
          f"F1 {raw_over[2]*100:.0f}%  FPR {raw_over[3]*100:.0f}%  Youden {raw_over[4]*100:.0f}")
    print(f"POST-VERIFIER : recall {fmt(post_over['recall'])}  prec {fmt(post_over['prec'])}  "
          f"F1 {fmt(post_over['f1'])}  FPR {fmt(post_over['fpr'])}  Youden {fmt(post_over['youden'])}")

    print("\n#### Per-finding precision")
    print(f"RAW           : {pf_raw[0]} on-class TP / {pf_raw[0]+pf_raw[1]} findings = {pf_raw[2]*100:.0f}%")
    print(f"POST-VERIFIER : {fmt(pf_post['prec'])} precision  "
          f"(surfaced {sum(pf_post['surfaced'])//n} avg, on-class TP {sum(pf_post['tp'])//n} avg)")

    print("\n#### Verifier impact")
    print(f"real bugs discarded by verifier : {fmt(disc_rates)} of RAW TPs")
    print(f"false positives removed (per-testcase FP {rraw['FP']} -> mean "
          f"{rraw['FP']-sum(fp_removed)//n})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
