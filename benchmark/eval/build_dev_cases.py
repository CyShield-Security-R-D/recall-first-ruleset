#!/usr/bin/env python3
"""Build development investigation cases from the real-CVE detection baseline.

Input: the committed baseline run (per-site findings on both sides of each fix) and
the knowledge base. Output: a vygl.eval-cases/1 file (default
benchmark/eval/cases/dev.yaml).

Selection, all mechanical:
  * ecosystem python or javascript (the corpus files TypeScript under javascript);
  * ground-truth class with a knowledge record (sql-injection, ssrf, path-traversal);
  * vulnerable side: a right-family finding at the annotated lines (the scorer's
    detection rule) -> truth `vulnerable`;
  * fixed side: a right-family finding at the fixed site's image (the scorer's
    site-negative rule), skipping large images and rewrites where the image does not
    localise the fix -> truth `not_vulnerable`, which assumes the maintainer's fix was
    effective;
  * the rule's own CWE must map to the same knowledge class, so the assessor gets the
    class the ground truth is about.

Labels are `derived` (taken from the fixing commit), never adjudicated for
resolvability: `truth.resolvable` and `truth.expected_verdict` stay null, so these
cases contribute to secondary outcomes (wrong dismissals, unsupported vulnerability
claims) but not to the primary outcome. This corpus shaped the rules; results on it
are development evidence (docs/eval/PROTOCOL.md section 2).

Trees are the sparse checkouts under vendor/cve/<CVE>/{vuln,fix} that
benchmark/fetch_cve.py creates; `benchmark/eval_investigation.py materialize`
fetches full trees for richer evidence.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import gzip
import json
import os
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO)

from vygl_rules.eval import cve as C  # noqa: E402
from vygl_rules.knowledge import KnowledgeBase  # noqa: E402

BASELINE = "benchmark/runs/2026-09-23-baseline-v2"
ECOS = ("python", "javascript")


def canonical(check_id: str) -> str:
    i = check_id.find("vygl.")
    return check_id[i:] if i >= 0 else check_id


def rule_path(rid: str) -> str:
    parts = rid.split(".")
    return os.path.join("rules", *parts[1:-1], parts[-1] + ".yaml")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--baseline", default=BASELINE)
    ap.add_argument("--out", default="benchmark/eval/cases/dev.yaml")
    ap.add_argument("--created", default=dt.date.today().isoformat())
    args = ap.parse_args()

    kb = KnowledgeBase.load(REPO)
    classes = set(kb.classes)
    cfg = C.ScoreConfig()
    cases, skipped = [], collections.Counter()
    seen = set()
    path = os.path.join(REPO, args.baseline, "evidence.vygl.jsonl.gz")
    with gzip.open(path, "rt", encoding="utf-8") as f:
        records = [json.loads(line) for line in f if line.strip()]
    for rec in sorted(records, key=lambda r: r["id"]):
        if rec.get("eco") not in ECOS or rec.get("class") not in classes:
            continue
        if not rec.get("eligible"):
            skipped["ineligible entry"] += 1
            continue
        fam = C.family(int(rec["cwe"]))
        project = rec["repo"].rstrip("/").removesuffix(".git").split("://", 1)[-1]
        for site in rec["sites"]:
            sides = []
            if site.get("lines") and site["vuln"]["acquisition"] in (
                    "verified-present", "unverified-present"):
                sides.append(("vulnerable", "vuln", site["path"], site["vuln"]["findings"],
                              lambda x, s=site: C._at_lines(x, s["lines"], cfg)))
            fx, image = site["fix"], site["fix"].get("image")
            if fx["acquisition"] in ("verified-present", "unverified-present") and image:
                rewrite = fx.get("similarity") is not None and \
                    fx["similarity"] < cfg.min_similarity
                if image["size"] > cfg.large_image or rewrite:
                    skipped["fixed image does not localise the fix"] += 1
                else:
                    lo, hi = image["start"], max(image["end"], image["start"])
                    sides.append(("fixed", "fix", site["fix_path"], fx["findings"],
                                  lambda x, lo=lo, hi=hi: C._near(x, lo, hi, cfg)))
            for side, sub, rel, findings, near in sides:
                for x in findings:
                    if not (set(x["cwes"]) & fam) or not near(x):
                        continue
                    rid = canonical(x["rule"])
                    if not os.path.isfile(os.path.join(REPO, rule_path(rid))):
                        skipped["rule file not found"] += 1
                        continue
                    cid, _ = kb.class_for_finding({"rule": {"id": rid, "cwe": x["cwes"]}})
                    if cid != rec["class"]:
                        skipped[f"rule CWE maps to {cid}, not {rec['class']}"] += 1
                        continue
                    key = (rec["id"], side, rid, rel, x["start"])
                    if key in seen:
                        continue
                    seen.add(key)
                    commit = rec["vuln_commit"] if side == "vulnerable" else rec["fix_commit"]
                    basis = ("annotated vulnerable site at the fix's parent commit (derived "
                             "from the fixing commit)") if side == "vulnerable" else (
                        "image of the annotated site at the fixing commit; assumes the "
                        "maintainer's fix was effective")
                    cases.append({
                        "id": f"dev-{len(cases) + 1:04d}",
                        "project": project,
                        "source": {"repo": rec["repo"], "commit": commit, "side": side,
                                   "tree": f"vendor/cve/{rec['id']}/{sub}",
                                   "tree_kind": "sparse"},
                        "locator": {"rule": rid, "path": rel, "line": int(x["start"])},
                        "truth": {"status": "vulnerable" if side == "vulnerable"
                                  else "not_vulnerable", "basis": basis,
                                  "resolvable": None, "expected_verdict": None},
                        "adjudication": {"kind": "derived", "by": None, "date": None,
                                         "disputed": False,
                                         "notes": "not adjudicated for resolvability"},
                        "exposure": {"collected": args.created, "public": True,
                                     "labels_seen_by": ["vygl-rules authors",
                                                        "the agent that built this set"],
                                     "note": "public CVE and fix; this corpus shaped the "
                                             "rules, and the defects may be in model "
                                             "training data"},
                        "refs": {"cve": rec["id"], "vuln_commit": rec["vuln_commit"],
                                 "fix_commit": rec["fix_commit"]},
                    })
    doc = {"schema": "vygl.eval-cases/1", "id": "dev-cve", "purpose": "development",
           "created": args.created,
           "description": "Findings of catalog rules at annotated CVE sites (vulnerable "
                          "side) and at the fixed sites' images (fixed side), in the three "
                          "knowledge classes. Derived labels; not adjudicated for "
                          "resolvability; sparse trees.",
           "generator": "benchmark/eval/build_dev_cases.py --baseline " + args.baseline,
           "cases": cases}
    out = os.path.join(REPO, args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write("# Generated by benchmark/eval/build_dev_cases.py -- do not edit by hand.\n")
        yaml.safe_dump(doc, f, sort_keys=False, width=100)
    spec = sum(1 for c in cases if kb.spec_for_rule(c["locator"]["rule"]))
    print(f"{len(cases)} cases ({sum(1 for c in cases if c['source']['side'] == 'vulnerable')} "
          f"vulnerable side, {sum(1 for c in cases if c['source']['side'] == 'fixed')} fixed "
          f"side) from {len({c['refs']['cve'] for c in cases})} CVEs in "
          f"{len({c['project'] for c in cases})} projects; {spec} from rules with a spec")
    for k, n in sorted(collections.Counter(c["locator"]["rule"] for c in cases).items()):
        print(f"  {n:3d}  {k}")
    for k, n in sorted(skipped.items()):
        print(f"  skipped {n}: {k}")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
