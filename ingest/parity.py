#!/usr/bin/env python3
"""Production-engine parity gate: every rule must load on opengrep --taint-intrafile.

The previous `make parity` only checked the engine's exit status and printed
nothing about which rules failed. Under --no-strict, opengrep 1.25.0 drops 29 catalog
rules it cannot parse -- exactly what production does, silently. This gate:

  * runs the engine the way the Vygl worker does (opengrep, --taint-intrafile,
    --no-strict) over the rule fixtures;
  * lists every rule the engine could not load, and any invocation-level error;
  * compares against ingest/known-unloadable-<engine>.txt, a recorded list of
    known-broken rules that may only shrink: a NEW unloadable rule fails the gate, a
    known one that now loads is reported so the list can be trimmed.

    python ingest/parity.py [--engine opengrep] [--update-known]
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(engine: str, rules: str) -> tuple[set[str], list[str], int]:
    name = os.path.basename(engine)
    cmd = [engine, "scan", "--json", "--no-strict", "--config", rules, rules]
    cmd += ["--taint-intrafile"] if "opengrep" in name else ["--metrics", "off"]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=7200)
    try:
        doc = json.loads(p.stdout)
    except json.JSONDecodeError:
        return set(), [f"engine produced no JSON (exit {p.returncode}): {p.stderr[-500:]}"], p.returncode
    unloadable, fatal = set(), []
    for e in doc.get("errors") or []:
        if str(e.get("level", "")).lower() != "error":
            continue
        rid = e.get("rule_id")
        if rid:
            unloadable.add(str(rid).split(".vygl.", 1)[-1] if ".vygl." in str(rid) else str(rid))
        elif not e.get("path"):
            fatal.append(str(e.get("message", ""))[:300])
    return {("vygl." + u) if not u.startswith("vygl.") else u for u in unloadable}, fatal, p.returncode


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--engine", default=shutil.which("opengrep") or "opengrep")
    ap.add_argument("--rules", default=os.path.join(REPO, "rules"))
    ap.add_argument("--update-known", action="store_true")
    args = ap.parse_args()
    name = "opengrep" if "opengrep" in os.path.basename(args.engine) else "semgrep"
    known_path = os.path.join(REPO, "ingest", f"known-unloadable-{name}.txt")
    known = set()
    if os.path.isfile(known_path):
        known = {ln.strip() for ln in open(known_path) if ln.strip() and not ln.startswith("#")}
    unloadable, fatal, code = run(args.engine, args.rules)
    for f in fatal:
        print(f"FATAL: {f}")
    new = sorted(unloadable - known)
    fixed = sorted(known - unloadable)
    print(f"{name}: {len(unloadable)} rule(s) did not load (known {len(known)}, new {len(new)}, "
          f"now loading {len(fixed)}); engine exit {code}")
    for r in new:
        print(f"  NEW unloadable: {r}")
    for r in fixed:
        print(f"  now loads (remove from {os.path.relpath(known_path, REPO)}): {r}")
    if args.update_known:
        with open(known_path, "w") as f:
            f.write(f"# Rules {name} cannot load under --no-strict (production drops them).\n"
                    "# This list may only shrink; ingest/parity.py fails on any rule not listed.\n")
            for r in sorted(unloadable):
                f.write(r + "\n")
        print(f"wrote {os.path.relpath(known_path, REPO)}")
        return 0
    return 1 if (new or fatal) else 0


if __name__ == "__main__":
    sys.exit(main())
