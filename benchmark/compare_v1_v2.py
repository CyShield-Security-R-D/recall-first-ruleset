#!/usr/bin/env python3
"""Explain, case by case, how scorer v2 differs from the frozen v1 on the same corpus.

v1 outcomes are recomputed from v1's own cache (benchmark/corpora/cve/); v2 outcomes
are read from a v2 run directory. Every CVE whose detection or discrimination label
changed is listed with the v2 reason, grouped by transition.

    python benchmark/compare_v1_v2.py RUN_DIR [--side vygl] [--out docs/evidence/x.md]
"""
from __future__ import annotations

import argparse
import collections
import importlib.util
import io
import json
import os
import sys
from contextlib import redirect_stdout

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def v1_outcomes(side: str) -> dict[str, dict]:
    spec = importlib.util.spec_from_file_location(
        "score_cve_v1", os.path.join(REPO, "benchmark", "score_cve_v1.py"))
    v1 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v1)
    entries = v1.load(sorted(__import__("glob").glob(
        os.path.join(REPO, "benchmark", "groundtruth", "cve", "*.yaml"))))
    det = [e for e in entries if e.get("sast_detectable", True)]
    if side == "vygl":
        engine, root, oracle = "opengrep", v1.RULES, False
    else:
        engine, root, oracle = "semgrep", v1.ORACLE, True
    with redirect_stdout(io.StringIO()):
        s = v1.score(det, engine, root, 3, oracle, 1800, True)
    out = {}
    missed = {m["id"] for m in s.get("misses", [])}
    for line in s["detail"]:
        mark, cid = line[2:8].strip(), line[9:].split()[0]
        out[cid] = {"flagged": mark in ("CAUGHT", "shape"), "discriminated": cid not in missed}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--side", default="vygl", choices=["vygl", "semgrep-rules"])
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    v1 = v1_outcomes(args.side)
    v2 = {}
    with open(os.path.join(args.run_dir, f"outcomes.{args.side}.jsonl")) as f:
        for line in f:
            o = json.loads(line)
            if o["eligible"]:
                v2[o["id"]] = o
    trans_det: dict[str, list] = collections.defaultdict(list)
    trans_disc: dict[str, list] = collections.defaultdict(list)
    for cid, o in sorted(v2.items()):
        a = v1.get(cid)
        if a is None:
            trans_det["absent in v1"].append((cid, "entry not scored by v1"))
            continue
        d1 = "detected" if a["flagged"] else "not_detected"
        if d1 != o["detection"]:
            trans_det[f"{d1} -> {o['detection']}"].append(
                (cid, "; ".join(o["detection_reasons"])[:220]))
        c1 = "discriminated" if a["discriminated"] else "not discriminated"
        c2 = "discriminated" if o["discrimination"] == "discriminated" else o["discrimination"]
        if (c1 == "discriminated") != (c2 == "discriminated"):
            trans_disc[f"{c1} -> {c2}"].append(
                (cid, "; ".join(o["discrimination_reasons"] or o["detection_reasons"])[:220]))
    L = [f"# Scorer v1 → v2 transitions ({args.side})", "",
         f"Run: `{os.path.relpath(args.run_dir, REPO)}`. v1 recomputed from its own cache. "
         f"{len(v2)} eligible cases.", ""]
    for title, tr in (("Detection", trans_det), ("Discrimination (per rule)", trans_disc)):
        n = sum(len(v) for v in tr.values())
        L += [f"## {title}: {n} case(s) changed", ""]
        for k, rows in sorted(tr.items(), key=lambda kv: -len(kv[1])):
            L += [f"### {k} ({len(rows)})", ""]
            L += [f"- `{cid}` — {why}" for cid, why in rows]
            L.append("")
    text = "\n".join(L) + "\n"
    if args.out:
        with open(args.out, "w") as f:
            f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
