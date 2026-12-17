#!/usr/bin/env python3
"""Licence gate for an MIT release (`make licence-check`, part of `make check` and CI).

Fails when:
  1. LICENSE is missing or is not the MIT License;
  2. a tracked text file (compressed .gz files included; Markdown, LICENSE, NOTICE and
     THIRD-PARTY-LICENSES/ excepted) carries, in a comment or a licence field, a licence
     notice that is not MIT-compatible (GPL family, Commons Clause, Semgrep Rules License,
     SSPL, BUSL, Elastic, GitLab EE, CC BY-SA / NC, MPL, EPL, proprietary, "All rights
     reserved"), or an SPDX identifier that is not on the allowlist in ATTRIBUTION.yaml;
  3. a rule (every rule in every rules/**/*.yaml|yml file) has a licence that is not on the
     allowlist, a rule written here is not MIT, a rule taken from upstream names a
     source/licence pair that ATTRIBUTION.yaml does not register, or the count per pair
     differs from ATTRIBUTION.yaml;
  4. an Apache-2.0 rule file does not keep its upstream licence header and a change note;
  5. a test file carries a third-party licence or copyright header but is not listed in a
     source's `fixtures` in ATTRIBUTION.yaml, a listed file is not tracked, or a listed
     Apache-2.0 test file has no change note;
  6. benchmark or evaluation data quotes upstream code: a `sink` field, an evidence item
     with its `text`, or an engine error that still quotes the code it failed on.

Only comment lines and licence fields are checked for notices, so a fixture string that
happens to contain "All rights reserved" as page text is not a notice. Files that discuss
licences rather than carry one are listed in DISCUSSES_LICENCES.
"""

from __future__ import annotations

import collections
import gzip
import json
import re
import subprocess
import sys

import yaml

BAD = re.compile(
    r"\b(A?GPL|LGPL)(-?v?\d(\.\d)?)?\b|GNU (Lesser |Library |Affero )?General Public License"
    r"|Commons Clause|Semgrep Rules License|Server Side Public License|\bSSPL\b"
    r"|Business Source License|\bBUSL\b|Elastic License|All rights reserved"
    r"|GitLab Enterprise Edition|\(EE\) licen[cs]e"
    r"|Creative Commons Attribution[- ](ShareAlike|NonCommercial)|\bCC[- ]BY[- ](SA|NC)\b"
    r"|Mozilla Public License|\bMPL[- ]?\d|Eclipse Public License|\bEPL[- ]?\d|\bproprietary\b",
    re.I)
SPDX = re.compile(r"SPDX-License-Identifier:\s*([\w.\-+ ()]+)")
COMMENT = re.compile(r"^\s*(//|#|/\*|\*|<!--|--|;|%|'|REM\b|\{\{!--|\{#|<%#)")
LICENCE_FIELD = re.compile(r"""(^|[\s{,])["']?(licen[cs]e|vygl_license)["']?\s*[:=]""", re.I)
HEADER = re.compile(r"License:|Copyright \(c\)|\(c\) Copyright|©", re.I)
PLACEHOLDER = "[upstream code omitted]"
# Files that mention licences as subject matter (this gate, provenance tooling).
DISCUSSES_LICENCES = {
    "ingest/licence_check.py", "ingest/provenance_inventory.py", "ingest/ingest.py",
    "benchmark/semgrep_gap.py",
}
TEST_DIRS = ("rules/", "probes/", "knowledge/tests/", "examples/")
DATA_DIRS = ("benchmark/", "docs/eval/")


def tracked() -> list[str]:
    out = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True)
    return [f for f in out.stdout.split("\n") if f]


def read_text(f: str) -> str | None:
    try:
        raw = open(f, "rb").read()
    except (FileNotFoundError, IsADirectoryError):
        return None
    if f.endswith(".gz"):
        try:
            raw = gzip.decompress(raw)
        except OSError:
            return None
    if b"\0" in raw[:8192]:
        return None
    return raw.decode("utf-8", errors="replace")


def walk_upstream_code(o, where: str, errors: list[str]) -> None:
    if isinstance(o, dict):
        if isinstance(o.get("sink"), str):
            errors.append(f"{where}: `sink` field quotes upstream code; use `sink_note`")
        if isinstance(o.get("text"), str) and "sha256" in o:
            errors.append(f"{where}: evidence item keeps the code text; keep path, lines and sha256")
        for v in o.values():
            walk_upstream_code(v, where, errors)
    elif isinstance(o, list):
        for v in o:
            walk_upstream_code(v, where, errors)
    elif isinstance(o, str) and ("was unexpected" in o or "Lexical error" in o) and "`" in o \
            and PLACEHOLDER not in o:
        errors.append(f"{where}: engine error quotes upstream code: {o[:80]!r}")


def check_data(f: str, text: str, errors: list[str]) -> None:
    name = f[:-3] if f.endswith(".gz") else f
    docs = []
    try:
        if name.endswith(".jsonl"):
            docs = [json.loads(l) for l in text.split("\n") if l.strip()]
        elif name.endswith(".json"):
            docs = [json.loads(text)]
        elif name.endswith((".yaml", ".yml")):
            docs = list(yaml.safe_load_all(text))
        elif name.endswith(".md"):
            for n, line in enumerate(text.split("\n"), 1):
                if re.match(r"^\s*-?\s*sink:\s*`", line):
                    errors.append(f"{f}:{n}: `sink` line quotes upstream code")
    except (ValueError, yaml.YAMLError):
        return
    before = len(errors)
    for d in docs:
        walk_upstream_code(d, f, errors)
    if len(errors) - before > 3:  # a few lines per file are enough to act on
        del errors[before + 3:]
        errors.append(f"{f}: further quotes of upstream code omitted")


def main() -> int:
    attr = yaml.safe_load(open("ATTRIBUTION.yaml", encoding="utf-8")) or {}
    allow = set(attr.get("allowlist") or [])
    sources = attr.get("sources") or []
    errors: list[str] = []
    files = tracked()
    tracked_set = set(files)

    try:
        lic = open("LICENSE", encoding="utf-8").read()
        if not (lic.startswith("MIT License") and "Permission is hereby granted, free of charge" in lic):
            errors.append("LICENSE is not the MIT License text")
    except FileNotFoundError:
        errors.append("LICENSE is missing")

    # 5. test files taken from upstream
    listed: dict[str, dict] = {}
    for s in sources:
        for fx in s.get("fixtures") or []:
            listed[fx] = s
            if fx not in tracked_set:
                errors.append(f"ATTRIBUTION.yaml: {s['id']} lists {fx}, which is not tracked")

    rule_files = []
    for f in files:
        if f.startswith("THIRD-PARTY-LICENSES/") or f in DISCUSSES_LICENCES or f in ("LICENSE", "NOTICE"):
            continue
        is_rule = f.startswith("rules/") and f.endswith((".yaml", ".yml"))
        if is_rule:
            rule_files.append(f)
        text = read_text(f)
        if text is None:
            continue
        if f.startswith(DATA_DIRS):
            check_data(f, text, errors)
        if f.endswith(".md"):
            continue
        lines = text.split("\n")
        for n, line in enumerate(lines, 1):
            m = SPDX.search(line)
            if m and m.group(1).strip() not in allow:
                errors.append(f"{f}:{n}: SPDX identifier not on the allowlist: {m.group(1).strip()}")
            if (COMMENT.match(line) or LICENCE_FIELD.match(line)) and BAD.search(line):
                errors.append(f"{f}:{n}: licence notice that is not MIT-compatible: {line.strip()[:100]}")
        if f.startswith(TEST_DIRS) and not is_rule:
            head = [l for l in lines[:12] if COMMENT.match(l) and HEADER.search(l) and not SPDX.search(l)]
            if head and f not in listed:
                errors.append(f"{f}: third-party header ({head[0].strip()[:60]}) but not listed in "
                              "a source's fixtures in ATTRIBUTION.yaml")
            if f in listed and listed[f].get("license") == "Apache-2.0" and \
                    not any("Modified for vygl-rules" in l for l in lines[:12]):
                errors.append(f"{f}: Apache-2.0 test file without a change note (Apache-2.0 section 4(b))")

    # 3, 4. rules
    registered = {}
    for s in sources:
        if s.get("rule_count"):
            registered[(s.get("metadata_source", s["id"]), s.get("license"))] = s
    want = collections.Counter({k: s["rule_count"] for k, s in registered.items()})
    have: collections.Counter = collections.Counter()
    for f in rule_files:
        text = read_text(f) or ""
        try:
            doc = yaml.safe_load(text) or {}
        except yaml.YAMLError as e:
            errors.append(f"{f}: cannot parse: {e}")
            continue
        for r in doc.get("rules") or []:
            m = (r or {}).get("metadata") or {}
            rid = r.get("id", "?")
            vl = m.get("vygl_license")
            for k in ("license", "licence"):
                if k in m and str(m[k]).strip() not in allow:
                    errors.append(f"{f}: {rid}: metadata {k} not on the allowlist: {str(m[k])[:60]}")
            if m.get("vygl_provenance") == "vendored":
                key = (m.get("vygl_source"), vl)
                if vl not in allow:
                    errors.append(f"{f}: {rid}: vendored rule licence not on the allowlist: {vl}")
                elif key not in registered:
                    errors.append(f"{f}: {rid}: source/licence {key} not registered in ATTRIBUTION.yaml")
                have[key] += 1
                if vl == "Apache-2.0":
                    head = re.split(r"(?m)^rules:", text, maxsplit=1)[0]
                    if "License:" not in head or "Modified for vygl-rules" not in head:
                        errors.append(f"{f}: Apache-2.0 rule without its upstream licence header and "
                                      "change note (Apache-2.0 section 4(b), 4(c))")
            elif vl not in (None, "MIT"):
                errors.append(f"{f}: {rid}: rule written here must be MIT, not {vl}")
    if want != have:
        errors.append(f"rules per source/licence {dict(have)} do not match ATTRIBUTION.yaml {dict(want)}")

    for e in errors:
        print("error:", e, file=sys.stderr)
    if errors:
        return 1
    per_lic = collections.Counter()
    for (_src, lic_), n in have.items():
        per_lic[lic_] += n
    print(f"licence check passed: MIT LICENSE present; rules taken from upstream {dict(per_lic)}; "
          f"{len(listed)} upstream test files listed; no non-MIT-compatible notice and no quoted "
          "upstream code in data.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
