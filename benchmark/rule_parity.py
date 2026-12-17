#!/usr/bin/env python3
"""Compare the detections of two versions of the same rules on the same targets.

Used for two different claims, which must stay separate:

* a descriptive-metadata change (e.g. adding metadata.vygl_spec) must leave every
  detection identical -- any difference fails the check;
* a rule-logic change is *measured*: every added and removed finding is listed per
  rule, per engine, per target group (fixtures, semantic tests, dev-corpus files).

    python benchmark/rule_parity.py --before DIR --after rules/... [--after ...] \
        --out docs/evidence/<name>.json [--require-identical]

``--before`` is a directory holding copies of the old rule files (any layout); the
rules are matched by rule id. Targets: each rule's paired fixture and semantic tests
(from its spec when one exists) plus, with --cve, every annotated file of the real-CVE
corpus in the rules' languages (vulnerable and fixed trees).

Files the engine did not scan completely on either side are rescanned at low
concurrency; a difference confined to files still incomplete afterwards is reported
as unresolved (exit 3 under --require-identical), never as identical or different.
"""
from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)

from vygl_rules import engine as E  # noqa: E402
from vygl_rules.eval import cve  # noqa: E402
from vygl_rules.knowledge import KnowledgeBase  # noqa: E402
from vygl_rules.normalize import rule_id_of  # noqa: E402


def rule_meta(path: str) -> tuple[str, list[str]]:
    with open(path, encoding="utf-8") as f:
        r = yaml.safe_load(f)["rules"][0]
    langs = [E.LANG_ALIASES.get(str(x).lower(), str(x).lower()) for x in r["languages"]]
    return r["id"], langs


def targets_for(after_files: list[str], kb: KnowledgeBase, with_cve: bool) -> dict:
    groups: dict[str, set[str]] = collections.defaultdict(set)
    langs: set[str] = set()
    for p in after_files:
        rid, ls = rule_meta(p)
        langs |= set(ls)
        # the fixture next to the rule file, else the checkout's fixture for that rule id
        # (so frozen snapshot copies of rules still scan the real fixtures)
        parts = rid.split(".")
        stems = [os.path.splitext(p)[0],
                 os.path.join(REPO, "rules", *parts[1:-1], parts[-1])]
        for stem in stems:
            found = [stem + ext for ext in (".py", ".js", ".ts", ".tsx")
                     if os.path.isfile(stem + ext)]
            if found:
                groups["fixtures"].update(os.path.abspath(f) for f in found)
                break
        spec = kb.spec_for_rule(rid)
        if spec:
            for f in (spec.doc.get("tests") or {}).get("semantic") or []:
                groups["semantic"].add(os.path.join(REPO, f))
    langs = E.covered_languages(langs)
    if with_cve:
        for e in cve.load_groundtruth(cve.default_groundtruth(REPO)):
            for f in e.get("files") or []:
                if E.lang_of(f["path"]) not in langs:
                    continue
                for tree, rel in (("vuln", f["path"]), ("fix", f.get("fix_path", f["path"]))):
                    p = os.path.join(REPO, "vendor", "cve", e["id"], tree, rel)
                    if os.path.isfile(p):
                        groups["cve"].add(os.path.abspath(p))
    return {k: sorted(v) for k, v in groups.items()}


def scan_files(eng: E.EngineIdentity, files: list[str], targets: list[str], ids: list[str],
               opts: E.ScanOptions) -> dict:
    """target -> (complete?, findings, problems)."""
    recs = E.scan(eng, E.ConfigSet.from_paths(files), targets, opts)
    out = {}
    for t, rec in recs.items():
        problems = []
        if rec["status"] not in (E.OK, E.UNSUPPORTED):
            problems.append(f"{os.path.relpath(t, REPO)}: {rec['status']}")
        for d in rec.get("config_diagnostics") or []:
            if d["kind"] in ("rules-unloadable", "rules-skipped"):
                problems.append(f"{d['kind']}: {d.get('rule_ids')}")
        found = {(rule_id_of(r["check_id"], ids), os.path.relpath(t, REPO),
                  r["start"]["line"], r["start"].get("col", 0), r["end"]["line"],
                  r["end"].get("col", 0)) for r in rec["findings"]}
        out[t] = (not problems, found, problems)
    return out


# A file the engine did not scan completely (timeout, partial parse, crash) says
# nothing about the rules: under load a rule timeout on one side alone looks like a
# detection change. Such files are rescanned on both sides at low concurrency with a
# longer per-rule timeout; any that are still incomplete are reported as unresolved.
RETRY = dict(jobs=1, rule_timeout=180)


def compare(eng: E.EngineIdentity, before: list[str], after: list[str], targets: list[str],
            ids: list[str]) -> dict:
    opts = E.ScanOptions(taint_intrafile=eng.is_opengrep, dataflow_traces=False)
    b = scan_files(eng, before, targets, ids, opts)
    a = scan_files(eng, after, targets, ids, opts)
    retry = sorted(t for t in targets if not (b[t][0] and a[t][0]))
    if retry:
        ropts = E.ScanOptions(taint_intrafile=eng.is_opengrep, dataflow_traces=False, **RETRY)
        b.update(scan_files(eng, before, retry, ids, ropts))
        a.update(scan_files(eng, after, retry, ids, ropts))
    fb = set().union(*(b[t][1] for t in targets)) if targets else set()
    fa = set().union(*(a[t][1] for t in targets)) if targets else set()
    incomplete = {os.path.relpath(t, REPO) for t in targets if not (b[t][0] and a[t][0])}
    added, removed = sorted(fa - fb), sorted(fb - fa)
    return {"before": len(fb), "after": len(fa),
            "added": [list(x) for x in added if x[1] not in incomplete],
            "removed": [list(x) for x in removed if x[1] not in incomplete],
            "unresolved": [list(x) for x in added + removed if x[1] in incomplete],
            "retried": [os.path.relpath(t, REPO) for t in retry],
            "incomplete_after_retry": sorted(incomplete),
            "scan_problems_before": sorted({p for t in targets for p in b[t][2]}),
            "scan_problems_after": sorted({p for t in targets for p in a[t][2]})}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--before", required=True, help="directory with the old rule files")
    ap.add_argument("--after-dir", default=None,
                    help="directory with frozen copies of the new rule files (instead of --after)")
    ap.add_argument("--after", action="append", default=[], help="new rule file(s)")
    ap.add_argument("--engine", action="append", default=None)
    ap.add_argument("--cve", action="store_true", help="include the real-CVE corpus files")
    ap.add_argument("--out", default=None)
    ap.add_argument("--label", default="")
    ap.add_argument("--require-identical", action="store_true")
    args = ap.parse_args()

    kb = KnowledgeBase.load(REPO)
    after = [os.path.abspath(p) for p in args.after]
    if args.after_dir:
        after += sorted(glob.glob(os.path.join(os.path.abspath(args.after_dir), "**", "*.yaml"),
                                  recursive=True))
    if not after:
        ap.error("give --after files or --after-dir")
    before = sorted(glob.glob(os.path.join(args.before, "**", "*.yaml"), recursive=True))
    ids_after = sorted(rule_meta(p)[0] for p in after)
    ids_before = sorted(rule_meta(p)[0] for p in before)
    if ids_after != ids_before:
        print(f"rule ids differ: before {ids_before} after {ids_after}", file=sys.stderr)
        return 2
    groups = targets_for(after, kb, args.cve)
    report = {"label": args.label, "rules": ids_after, "targets": {k: len(v) for k, v in
                                                                    groups.items()},
              "engines": {}, "identical": True, "unresolved": False}
    for name in args.engine or ["opengrep", "semgrep"]:
        eng = E.identify_engine(name)
        per = {}
        for g, targets in groups.items():
            r = compare(eng, before, after, targets, ids_after)
            per[g] = r
            if r["added"] or r["removed"]:
                report["identical"] = False
            if r["unresolved"]:
                report["unresolved"] = True
            print(f"{eng.name} {eng.version} {g:<9} targets {len(targets):>4}  findings "
                  f"{r['before']} -> {r['after']}  (+{len(r['added'])} / -{len(r['removed'])})"
                  + (f"  retried {len(r['retried'])}" if r["retried"] else "")
                  + (f"  incomplete {len(r['incomplete_after_retry'])}"
                     if r["incomplete_after_retry"] else "")
                  + (f"  unresolved differences {len(r['unresolved'])}"
                     if r["unresolved"] else ""))
        report["engines"][f"{eng.name} {eng.version}"] = per
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w") as f:
            json.dump(report, f, indent=1)
            f.write("\n")
    if not report["identical"]:
        print("DIFFERENT")
    elif report["unresolved"]:
        print("identical on completely scanned files; differences on incompletely scanned "
              "files are unresolved")
    else:
        print("identical")
    if args.require_identical and not report["identical"]:
        return 1
    return 3 if args.require_identical and report["unresolved"] else 0


if __name__ == "__main__":
    sys.exit(main())
