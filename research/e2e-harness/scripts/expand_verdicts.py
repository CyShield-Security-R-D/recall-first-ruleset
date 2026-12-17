#!/usr/bin/env python3
"""Expand the per-fingerprint verdict checkpoint back to one row per finding, so
`pipeline.score_e2e` scores over all N findings (== the platform, which caches by
fingerprint but scores every finding).

Usage: python -m scripts.expand_verdicts --findings out/findings.json \
           --ckpt out/verdicts_run1.jsonl --out out/scoreshape_run1.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os


def fingerprint(f: dict) -> str:
    norm = " ".join((f.get("snippet") or "").split())
    key = f"{f.get('scan_type')}|{f.get('rule_id_external')}|{f.get('file_path')}|{f.get('start_line')}|{norm}"
    return hashlib.sha256(key.encode()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--findings", required=True)
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    verdict_by_fp = {}
    for line in open(args.ckpt):
        line = line.strip()
        if line:
            r = json.loads(line)
            verdict_by_fp[r["fp"]] = r.get("verdict")

    findings = json.load(open(args.findings))
    rows, missing = [], 0
    for f in findings:
        fp = fingerprint(f)
        if fp not in verdict_by_fp:
            missing += 1
        rows.append({
            "file": os.path.basename(f.get("file_path") or ""),
            "cwes": f.get("cwes") or [],
            "verdict": verdict_by_fp.get(fp),
        })
    json.dump(rows, open(args.out, "w"), indent=2)
    print(f"expanded {len(rows)} findings -> {args.out} "
          f"(unique verdicts {len(verdict_by_fp)}, findings w/o verdict {missing})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
