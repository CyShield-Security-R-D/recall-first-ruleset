#!/usr/bin/env python3
"""Generate audit-tier companion rules for context-anchored taint rules.

WHY. 504 of vygl's 880 taint rules (57%) anchor `pattern-sources` to a framework
request object -- `pattern-inside: "$RT $FN(..., HttpRequest $REQ, ...) { ... }"`,
`class $C : Controller { ... }`, and so on. That anchoring was added to cut false
positives and it worked, but it also made the rules blind to the single most common
shape in real code: a handler that takes the request and passes a string down to a
helper. From the helper's point of view the taint is an ordinary parameter, and no
anchored rule can see it. Measured on semgrep's own C# SSRF fixtures, vygl detected
0 of 26 annotated positives for exactly this reason.

WHAT. For each target rule this emits a sibling rule with

  * the SAME sinks, sanitizers and propagators -- the detection logic is unchanged;
  * sources replaced by "any parameter of the enclosing function", per language;
  * `confidence: LOW`, `subcategory: [audit]`, severity WARNING.

The original rule is never modified, so nothing that passes today can regress: the
audit tier is purely additive, independently gate-able, and deletable in one command
if it does not pay for itself. This mirrors how the oracle ships the same detections
(`confidence: LOW, subcategory: audit`) and it is the tier the downstream LLM
verifier exists to triage.

Fixture synthesis is SELF-CHECKING: a generated rule whose generated fixture does not
actually trip it is reported and skipped rather than committed. Run `make test` after.

    python ingest/gen_audit_tier.py --list                    # candidates, by language
    python ingest/gen_audit_tier.py rules/csharp/aspnetcore/ssrf-httpclient.yaml
    python ingest/gen_audit_tier.py --lang csharp --limit 10 --write
"""
from __future__ import annotations

import argparse
import copy
import os
import re
import subprocess
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = os.path.join(REPO, "rules")
ENGINE = os.environ.get("VYGL_ENGINE", "opengrep")

ANCHOR_KEYS = {"pattern-inside", "pattern-not-inside"}

# ---- per-language "the taint is a parameter of the enclosing function" source.
# Each was validated against a hand-written positive+negative pair before being
# wired in here (see the loop ledger); `focus-metavariable` (rather than a bare
# `pattern: $X`) keeps the source anchored to the parameter bound by the enclosing
# `pattern-inside`, which is what lint.py's error-tier unanchored-source detector
# requires -- and is the shape already shipping in
# vygl.java.hibernate.entitymanager-createquery-injection.
PARAM_SOURCE: dict[str, list] = {
    "java": [{"patterns": [
        {"focus-metavariable": "$X"},
        {"pattern-either": [
            {"pattern-inside": "$RT $FN(..., String $X, ...) { ... }"},
            {"pattern-inside": "$RT $FN(..., CharSequence $X, ...) { ... }"},
            {"pattern-inside": "$RT $FN(..., String[] $X, ...) { ... }"},
            {"pattern-inside": "$RT $FN(..., Object $X, ...) { ... }"},
        ]},
    ]}],
    "csharp": [{"patterns": [
        {"focus-metavariable": "$X"},
        {"pattern-either": [
            {"pattern-inside": "$RT $FN(..., string $X, ...) { ... }"},
            {"pattern-inside": "$RT $FN(..., String $X, ...) { ... }"},
            {"pattern-inside": "$RT $FN(..., Uri $X, ...) { ... }"},
            {"pattern-inside": "$RT $FN(..., object $X, ...) { ... }"},
        ]},
    ]}],
    "python": [{"patterns": [
        {"focus-metavariable": "$X"},
        {"pattern-inside": "def $FN(..., $X, ...):\n    ...\n"},
        {"pattern-not": "self"},
        {"pattern-not": "cls"},
    ]}],
    "javascript": [{"patterns": [
        {"focus-metavariable": "$X"},
        {"pattern-either": [
            {"pattern-inside": "function $FN(..., $X, ...) { ... }"},
            {"pattern-inside": "function (..., $X, ...) { ... }"},
            {"pattern-inside": "(..., $X, ...) => { ... }"},
            {"pattern-inside": "$FN(..., $X, ...) { ... }"},
        ]},
    ]}],
    "go": [{"patterns": [
        {"focus-metavariable": "$X"},
        {"pattern-either": [
            {"pattern-inside": "func $FN(..., $X string, ...) { ... }"},
            {"pattern-inside": "func ($R $T) $FN(..., $X string, ...) { ... }"},
            {"pattern-inside": "func $FN(..., $X []byte, ...) { ... }"},
            {"pattern-inside": "func ($R $T) $FN(..., $X []byte, ...) { ... }"},
        ]},
    ]}],
    "php": [{"patterns": [
        {"focus-metavariable": "$X"},
        {"pattern-inside": "function $FN(..., $X, ...) { ... }"},
    ]}],
    "ruby": [{"patterns": [
        {"focus-metavariable": "$X"},
        {"pattern-inside": "def $FN(..., $X, ...)\n  ...\nend\n"},
    ]}],
}
PARAM_SOURCE["typescript"] = PARAM_SOURCE["javascript"]

LANG_EXT = {"java": ".java", "csharp": ".cs", "python": ".py", "javascript": ".js",
            "typescript": ".ts", "go": ".go", "php": ".php", "ruby": ".rb"}

# fixture scaffolds: {SINK_BAD}/{SINK_OK} are rendered sink calls, TAINT is the param
FIXTURE: dict[str, str] = {
    "java": '''public class {CLS} {{
    public void bad(String taint) throws Exception {{
        // ruleid: {RID}
        {SINK_BAD}
    }}

    public void good() throws Exception {{
        // ok: {RID}
        {SINK_OK}
    }}
}}
''',
    "csharp": '''using System;

public class {CLS}
{{
    public void Bad(string taint)
    {{
        // ruleid: {RID}
        {SINK_BAD}
    }}

    public void Good()
    {{
        // ok: {RID}
        {SINK_OK}
    }}
}}
''',
    "python": '''def bad(taint):
    # ruleid: {RID}
    {SINK_BAD}


def good():
    # ok: {RID}
    {SINK_OK}
''',
    "javascript": '''function bad(taint) {{
  // ruleid: {RID}
  {SINK_BAD}
}}

function good() {{
  // ok: {RID}
  {SINK_OK}
}}
''',
    "go": '''package main

func bad(taint string) {{
	// ruleid: {RID}
	{SINK_BAD}
}}

func good() {{
	// ok: {RID}
	{SINK_OK}
}}
''',
    "php": '''<?php
function bad($taint) {{
    // ruleid: {RID}
    {SINK_BAD}
}}

function good() {{
    // ok: {RID}
    {SINK_OK}
}}
''',
    "ruby": '''def bad(taint)
  # ruleid: {RID}
  {SINK_BAD}
end

def good
  # ok: {RID}
  {SINK_OK}
end
''',
}
FIXTURE["typescript"] = FIXTURE["javascript"]
TAINT_NAME = {"php": "$taint"}


def walk(node):
    if isinstance(node, dict):
        for k, v in node.items():
            yield k, v
            yield from walk(v)
    elif isinstance(node, list):
        for v in node:
            yield from walk(v)


def is_anchored(rule: dict) -> bool:
    return any(k in ANCHOR_KEYS for k, _ in walk(rule.get("pattern-sources") or []))


def collect_sink_patterns(rule: dict) -> list[tuple[str, dict[str, str]]]:
    """Every literal sink `pattern:` with the metavariable-regex constraints in scope."""
    out: list[tuple[str, dict[str, str]]] = []

    def rec(node, cons: dict[str, str]):
        if isinstance(node, dict):
            # constraints declared alongside the patterns in the same block apply to them
            local = dict(cons)
            mvr = node.get("metavariable-regex")
            if isinstance(mvr, dict) and mvr.get("metavariable"):
                local[str(mvr["metavariable"]).lstrip("$")] = str(mvr.get("regex", ""))
            for item in node.get("patterns", []) or []:
                if isinstance(item, dict):
                    mv2 = item.get("metavariable-regex")
                    if isinstance(mv2, dict) and mv2.get("metavariable"):
                        local[str(mv2["metavariable"]).lstrip("$")] = str(mv2.get("regex", ""))
            for k, v in node.items():
                if k == "pattern" and isinstance(v, str):
                    out.append((v, local))
                elif k.startswith("pattern-not") or k == "metavariable-regex":
                    continue
                else:
                    rec(v, local)
        elif isinstance(node, list):
            for v in node:
                rec(v, cons)

    rec(rule.get("pattern-sinks") or [], {})
    return out


MV = re.compile(r"\$([A-Z][A-Z0-9_]*)")
# `(fully.qualified.Type $VAR).method(...)` -- the type-anchored receiver form the
# D1 remediation introduced across the ruleset. It is the single most common sink
# shape here, so rendering it is what decides the generator's coverage.
TYPED_RECV = re.compile(r"^\(\s*([\w.<>\[\]]+)\s+\$([A-Z][A-Z0-9_]*)\s*\)\.(.+)$")
DECL = {
    "java": "{t} {v} = null;",
    "csharp": "{t} {v} = null;",
    "go": "var {v} {t}",
    "typescript": "let {v}: any;",
}


def mv_name(mv: str, constraints: dict[str, str]) -> str:
    """Concrete identifier for a metavariable, honouring a metavariable-regex.

    A sink like `$JDBC.$Q($SQL, ...)` constrained to `regex: (query|update|execute)`
    only fires on those names, so the fixture has to use one of them -- a generic
    `q(...)` would silently produce a fixture the rule cannot match.
    """
    rx = constraints.get(mv)
    if rx:
        m = re.search(r"\(?\^?([A-Za-z_][A-Za-z0-9_]*)", rx)
        if m:
            return m.group(1)
    w = mv.lower()
    return {"m": "call", "meth": "call", "method": "call", "fn": "call",
            "f": "call", "q": "query"}.get(w, w)


def render_sink(pat: str, lang: str, taint: str,
                constraints: dict[str, str] | None = None) -> list[str] | None:
    """Turn a sink PATTERN into plausible source lines (declarations + the call).

    Returns None for shapes we cannot render confidently -- a fixture we are not sure
    about is worse than no fixture, and the caller verifies whatever survives anyway.
    """
    constraints = constraints or {}
    p = pat.strip()
    if "\n" in p or "(" not in p or p == "...":
        return None
    decls: list[str] = []
    m = TYPED_RECV.match(p)
    if m:
        typ, var, rest = m.group(1), m.group(2), m.group(3)
        if lang not in DECL:
            return None
        recv = var.lower()
        decls.append(DECL[lang].format(t=typ, v=recv))
        p = f"{recv}.{rest}"
    if p.startswith("(") or "<..." in p:
        return None
    p = re.sub(r"\(\s*\.\.\.\s*\)", f"({taint})", p, count=1)
    p = re.sub(r"\(\s*([^()]*?),\s*\.\.\.\s*\)", lambda mm: f"({mm.group(1)})", p, count=1)
    if "..." in p:
        return None
    # the tainted argument: a sink like `$JDBC.$Q($SQL)` carries the taint in $SQL,
    # not in the receiver or the method name, so bind the first metavariable that
    # appears inside the argument list to the fixture's tainted parameter
    args = re.search(r"\(([^()]*)\)", p)
    if args and taint not in p:
        first = MV.search(args.group(1))
        if not first:
            return None
        hole = "$" + first.group(1)
        p = p[:args.start(1)] + args.group(1).replace(hole, taint, 1) + p[args.end(1):]
    p = MV.sub(lambda mm: mv_name(mm.group(1), constraints), p)
    if "$" in p and lang != "php":
        return None
    if taint not in p:
        return None
    if lang in ("java", "csharp", "go", "php", "javascript", "typescript"):
        p = p.rstrip(";") + ";"
    if lang == "go":
        p = "_ = " + p if p.startswith("var ") else p
    return decls + [p]


def literal_for(lang: str) -> str:
    return '"safe"'


def build_audit(rule: dict, lang: str) -> dict | None:
    if lang not in PARAM_SOURCE:
        return None
    a = copy.deepcopy(rule)
    a["id"] = rule["id"] + "-audit"
    a["severity"] = "WARNING"
    a["pattern-sources"] = copy.deepcopy(PARAM_SOURCE[lang])
    md = a.setdefault("metadata", {})
    md["confidence"] = "LOW"
    md["subcategory"] = ["audit"]
    md["vygl_provenance"] = "net-new"
    md["vygl_audit_tier_of"] = rule["id"]
    a["message"] = (
        "AUDIT TIER (low confidence). " + str(rule.get("message", "")).strip() +
        "\nThe value reaching this sink arrives as a function parameter and is not "
        "validated in this file. Whether it is attacker-controlled depends on the "
        "callers, which intrafile analysis cannot see. Confirm the callers before "
        "acting on this finding."
    )
    return a


def gen_fixture(audit: dict, lang: str) -> str | None:
    taint = TAINT_NAME.get(lang, "taint")
    indent = {"python": "    ", "javascript": "  ", "typescript": "  ", "ruby": "  ",
              "go": "\t"}.get(lang, "        ")
    for pat, cons in collect_sink_patterns(audit):
        bad = render_sink(pat, lang, taint, cons)
        if not bad:
            continue
        ok = render_sink(pat, lang, literal_for(lang), cons)
        if not ok:
            continue
        cls = "".join(w.capitalize() for w in re.split(r"[^a-zA-Z0-9]",
                                                       audit["id"].split(".")[-1]) if w)
        # multi-line renders (a receiver declaration plus the call) keep the annotation
        # directly above the CALL, which is the line the engine reports
        def block(lines: list[str]) -> str:
            return ("\n" + indent).join(lines[:-1] + [lines[-1]]) if len(lines) > 1 else lines[0]
        bad_s, ok_s = block(bad), block(ok)
        if len(bad) > 1:
            head = ("\n" + indent).join(bad[:-1])
            bad_s = head + "\n" + indent + "@@ANN@@\n" + indent + bad[-1]
        if len(ok) > 1:
            head = ("\n" + indent).join(ok[:-1])
            ok_s = head + "\n" + indent + "@@OKANN@@\n" + indent + ok[-1]
        text = FIXTURE[lang].format(RID=audit["id"], SINK_BAD=bad_s, SINK_OK=ok_s,
                                    CLS=cls or "T")
        # when a declaration was inserted, move the annotation down past it
        cmt = {"python": "#", "ruby": "#"}.get(lang, "//")
        if "@@ANN@@" in text:
            text = re.sub(r"[ \t]*" + re.escape(cmt) + r" ruleid: " + re.escape(audit["id"]) + r"\n",
                          "", text, count=1)
            text = text.replace("@@ANN@@", f"{cmt} ruleid: {audit['id']}")
        if "@@OKANN@@" in text:
            text = re.sub(r"[ \t]*" + re.escape(cmt) + r" ok: " + re.escape(audit["id"]) + r"\n",
                          "", text, count=1)
            text = text.replace("@@OKANN@@", f"{cmt} ok: {audit['id']}")
        return text
    return None


def verify(rule_path: str, fixture_path: str) -> tuple[bool, str]:
    """Run the engine over the generated pair; the rule must fire on `bad` only."""
    try:
        p = subprocess.run(
            [ENGINE, "scan", "--json", "--taint-intrafile", "--no-strict",
             "--x-ignore-semgrepignore-files", "--no-git-ignore", "--timeout", "30",
             "--jobs", "2", "--config", rule_path, fixture_path],
            capture_output=True, text=True, timeout=300)
        import json
        data = json.loads(p.stdout or "{}")
    except Exception as e:  # noqa: BLE001 - reported, not raised
        return False, f"engine error: {e}"
    lines = {r["start"]["line"] for r in data.get("results", [])}
    src = open(fixture_path, encoding="utf-8").read().splitlines()
    # semgrep's contract: an annotation applies to the line immediately below it
    want = {i + 2 for i, l in enumerate(src) if "ruleid:" in l}
    forbid = {i + 2 for i, l in enumerate(src) if re.search(r"(?<!rule)\bok:", l)}
    if not lines:
        return False, "rule did not fire on the generated positive"
    if lines & forbid:
        return False, f"rule fired on the negative case (lines {sorted(lines & forbid)})"
    if not (lines & want):
        return False, f"fired on unexpected lines {sorted(lines)}, wanted {sorted(want)}"
    return True, f"ok ({len(lines)} finding(s))"


def candidates(lang_filter: str | None):
    for dp, _d, fs in os.walk(RULES):
        for fn in sorted(fs):
            if not fn.endswith((".yml", ".yaml")) or fn.endswith("-audit.yaml"):
                continue
            path = os.path.join(dp, fn)
            try:
                data = yaml.safe_load(open(path, encoding="utf-8", errors="ignore"))
            except yaml.YAMLError:
                continue
            for rule in (data or {}).get("rules", []) or []:
                if not isinstance(rule, dict) or rule.get("mode") != "taint":
                    continue
                langs = rule.get("languages") or []
                lang = langs[0] if langs else ""
                if lang not in PARAM_SOURCE:
                    continue
                if lang_filter and lang != lang_filter:
                    continue
                if not is_anchored(rule):
                    continue
                yield path, rule, lang


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("targets", nargs="*", help="specific rule YAMLs (default: --lang scan)")
    ap.add_argument("--lang")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--write", action="store_true", help="commit files (default: dry run)")
    args = ap.parse_args()

    if args.list:
        import collections
        c = collections.Counter(lang for _p, _r, lang in candidates(args.lang))
        for lang, n in c.most_common():
            print(f"{lang:<12}{n:>5} anchored taint rules")
        print(f"{'TOTAL':<12}{sum(c.values()):>5}")
        return 0

    if args.targets:
        work = []
        for t in args.targets:
            data = yaml.safe_load(open(t, encoding="utf-8"))
            for rule in (data or {}).get("rules", []) or []:
                langs = rule.get("languages") or []
                work.append((t, rule, langs[0] if langs else ""))
    else:
        work = list(candidates(args.lang))
    if args.limit:
        work = work[:args.limit]

    made = skipped = failed = 0
    for path, rule, lang in work:
        audit = build_audit(rule, lang)
        if audit is None:
            print(f"SKIP  {rule['id']}: no parameter-source template for {lang}")
            skipped += 1
            continue
        fixture_src = gen_fixture(audit, lang)
        if fixture_src is None:
            print(f"SKIP  {rule['id']}: no renderable sink (hand-write this fixture)")
            skipped += 1
            continue
        stem = os.path.splitext(path)[0] + "-audit"
        ypath, fpath = stem + ".yaml", stem + LANG_EXT[lang]
        open(ypath, "w").write(yaml.safe_dump({"rules": [audit]}, sort_keys=False,
                                              width=100, allow_unicode=True))
        open(fpath, "w").write(fixture_src)
        ok, why = verify(ypath, fpath)
        if not ok:
            print(f"FAIL  {audit['id']}: {why}")
            os.remove(ypath)
            os.remove(fpath)
            failed += 1
            continue
        if not args.write:
            os.remove(ypath)
            os.remove(fpath)
        print(f"{'WROTE' if args.write else 'DRY  '} {audit['id']}: {why}")
        made += 1
    print(f"\n{made} generated, {skipped} skipped, {failed} failed verification"
          f"{'' if args.write else '  (dry run — pass --write to commit)'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
