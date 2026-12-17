#!/usr/bin/env python3
"""Generate NOTICE from ATTRIBUTION.yaml.

Run via `make notice`. With --check (used in CI), regenerates in memory and
fails if the committed NOTICE is stale, instead of writing.
"""

from __future__ import annotations

import sys
import textwrap

import yaml

ATTRIBUTION = "ATTRIBUTION.yaml"
NOTICE = "NOTICE"

HEADER = """vygl-rules — THIRD-PARTY ATTRIBUTION NOTICE
============================================

This NOTICE is generated from ATTRIBUTION.yaml (`make notice`). It lists the
permissively-licensed upstream sources from which rules and test files in this
repository were taken. Rules and test files written for this project are not
listed here.

vygl-rules is released under the MIT License (see LICENSE). Files taken from
upstream keep their upstream licence, recorded per rule in metadata.vygl_license
and per test file in the `fixtures` lists of ATTRIBUTION.yaml.

Full upstream license texts are in THIRD-PARTY-LICENSES/<source>/.
"""


def render(data: dict) -> str:
    sources = data.get("sources") or []
    lines = [HEADER]
    if not sources:
        lines.append("No upstream sources yet — all current rules and test files are written here.\n")
        return "\n".join(lines)
    for s in sources:
        lines.append("-" * 60)
        lines.append(f"Source:   {s.get('name', s.get('id', '?'))}")
        lines.append(f"Repo:     {s.get('repo', '?')}")
        if s.get("commit"):
            lines.append(f"Commit:   {s['commit']}")
        lines.append(f"License:  {s.get('license', '?')}")
        if s.get("copyright"):
            lines.append(f"Copyright: {s['copyright']}")
        if s.get("rule_count"):
            lines.append(f"Rules:    {s['rule_count']}")
        if s.get("fixtures"):
            lines.append(f"Test files: {len(s['fixtures'])} (listed in ATTRIBUTION.yaml)")
        if s.get("license_file"):
            lines.append(f"Text:     {s['license_file']}")
        if s.get("note"):
            lines += ["", *textwrap.wrap(" ".join(str(s["note"]).split()), 76)]
        lines.append("")
    for n in data.get("other_notices") or []:
        lines.append("-" * 60)
        lines.append(n.get("name", "?"))
        lines += ["", *textwrap.wrap(" ".join(str(n.get("text", "")).split()), 76), ""]
    return "\n".join(lines)


def main() -> int:
    check = "--check" in sys.argv
    with open(ATTRIBUTION, encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    rendered = render(data)

    if check:
        try:
            with open(NOTICE, encoding="utf-8") as f:
                current = f.read()
        except FileNotFoundError:
            current = None
        if current != rendered:
            print("error: NOTICE is stale — run `make notice` and commit.", file=sys.stderr)
            return 1
        print("NOTICE is up to date.")
        return 0

    with open(NOTICE, "w", encoding="utf-8") as f:
        f.write(rendered)
    print(f"wrote {NOTICE} ({len(data.get('sources') or [])} source(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main())
