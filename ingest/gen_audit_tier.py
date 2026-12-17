#!/usr/bin/env python3
"""Generate audit-tier companion rules for context-anchored taint rules.

WHY. Most of vygl's taint rules anchor `pattern-sources` to a framework request
object. That anchoring cuts false positives, but it makes the rules blind to the most
common shape in real code: a handler that takes the request and passes a string down
to a helper. From the helper's point of view the taint is an ordinary parameter, and
no anchored rule can see it.

WHAT. For each target rule this emits a sibling rule (`<name>-audit.yaml`) with

  * the parent's sinks, sanitizers and propagators;
  * sources replaced by "any parameter of the enclosing function", per language,
    excluding callback parameters of iteration helpers (map, forEach, then, ...),
    which are elements of a value already in scope and not caller-supplied;
  * a FILE-LEVEL FRAMEWORK GATE (ingest/audit_gates.yaml): the parent's anchored
    source was the only thing tying it to its framework, so without a gate the
    companion fires in every file of the language. The gate is resolved pack first,
    then explicit parent metadata, then technology tags; a companion whose sinks are
    self-anchored is exempt and says why (`metadata.vygl_audit_gate`);
  * SINK OWNERSHIP: within one (language family, primary CWE) group a sink leaf is
    kept by exactly one companion, so siblings that converge on the same sinks once
    their sources are equalised report a site once. A companion left with no sink
    of its own is not emitted;
  * `confidence: LOW`, `subcategory: [audit]`, severity WARNING.

The parent rule is never modified.

Fixture synthesis is SELF-CHECKING. A generated pair is written only if
  (a) the rule fires on every `ruleid:` line and on no other line of its fixture,
  (b) the rule is silent on the same fixture with the gate evidence removed, and
  (c) the rule with its gate clause stripped still fires on that gate-less fixture
      (so (b) is the gate working, not a broken fixture). When the sink itself is
      bound to the gating import, (c) cannot hold and the gate is recorded as
      "inseparable from the sink binding".
Positives for JavaScript/TypeScript are the parent fixture's own `ruleid:` statements,
re-homed in a function whose parameters are the statement's free variables; negatives
include the parent's own `ok:` statements and an iteration-callback twin.

    python ingest/gen_audit_tier.py --list                    # candidates, by language
    python ingest/gen_audit_tier.py --regen --write           # rebuild every companion
    python ingest/gen_audit_tier.py --regen --check           # drift check, no engine
    python ingest/gen_audit_tier.py rules/csharp/aspnetcore/ssrf-httpclient.yaml --write
"""
from __future__ import annotations

import argparse
import collections
import concurrent.futures
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = os.path.join(REPO, "rules")
GATES_PATH = os.path.join(REPO, "ingest", "audit_gates.yaml")
HAND_FIXTURES = os.path.join(REPO, "ingest", "audit_fixtures")
ENGINE = os.environ.get("VYGL_ENGINE", "opengrep")
# engine that runs the fixtures in CI ("" disables the cross-check)
FIXTURE_ENGINE = os.environ.get("VYGL_FIXTURE_ENGINE", "semgrep")

ANCHOR_KEYS = {"pattern-inside", "pattern-not-inside"}


def load_gates(path: str = GATES_PATH) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


GATES = load_gates()


def iteration_exclusion() -> dict:
    """`pattern-not-inside` clause: $X is a callback parameter of an iteration helper."""
    names = "|".join(GATES.get("iteration_helpers") or [])
    return {"pattern-not-inside": {"patterns": [
        {"pattern-either": [
            {"pattern": "$RCVR.$ITER(..., (..., $X, ...) => ..., ...)"},
            {"pattern": "$RCVR.$ITER(..., function (..., $X, ...) { ... }, ...)"},
            {"pattern": "$RCVR.$ITER(..., function $ITERFN(..., $X, ...) { ... }, ...)"},
        ]},
        {"metavariable-regex": {"metavariable": "$ITER", "regex": f"^({names})$"}},
    ]}}


def iteration_propagator() -> dict:
    """Taint of a collection reaches the callback parameters of its iteration helpers.

    Together with `iteration_exclusion` this states the premise exactly: an iteration
    callback parameter is an element of a value already in scope, so it is tainted when
    (and only when) that value is -- not because it happens to be a parameter.

    The collection is the receiver (`xs.map(cb)`) or, for the helper libraries, the first
    argument (`_.map(xs, cb)`, `async.filter(xs, cb, done)`). The exclusion matches both
    spellings (it only looks at the helper name), so the propagator must too, or an
    element of a tainted collection is lost whenever a library does the iterating.
    """
    names = "|".join(GATES.get("iteration_helpers") or [])
    return {"patterns": [
        {"pattern-either": [
            {"pattern": "$VYGLCOLL.$VYGLITER(..., (..., $VYGLEL, ...) => ..., ...)"},
            {"pattern": "$VYGLCOLL.$VYGLITER(..., function (..., $VYGLEL, ...) { ... }, ...)"},
            {"pattern": "$VYGLLIB.$VYGLITER($VYGLCOLL, ..., (..., $VYGLEL, ...) => ..., ...)"},
            {"pattern": "$VYGLLIB.$VYGLITER($VYGLCOLL, ..., function (..., $VYGLEL, ...) { ... }, ...)"},
        ]},
        {"metavariable-regex": {"metavariable": "$VYGLITER", "regex": f"^({names})$"}},
    ], "from": "$VYGLCOLL", "to": "$VYGLEL"}


# ---- per-language "the taint is a parameter of the enclosing function" source.
# `focus-metavariable` (rather than a bare `pattern: $X`) keeps the source anchored
# to the parameter bound by the enclosing `pattern-inside`.
#
# PRIVATE METHODS ARE NOT EXCLUDED. It is tempting to say that a private method's
# parameter is not handed in by an unseen caller, because every caller is in the same
# file and intrafile taint follows the value from the calling method's own parameter.
# That only holds when the caller's value is itself a tracked source. The ordinary
# shapes are the opposite: a public method takes a request/DTO object (not one of the
# tracked types) and passes `dto.getName()` to a private helper; the helper is bound
# through a method reference (`this::run`), a lambda, or an extension receiver. None of
# those is followed from a tracked parameter, so excluding private parameters makes the
# helper -- the exact shape this tier exists for -- invisible. Measured: the exclusion
# removed nothing on the in-house repositories (no Java or C# there) and lost a credited
# CVE detection (CVE-2026-44788) before an extension-method special case was added.
def _typed_params(types: list[str]) -> list:
    inside = [{"pattern-inside": f"$RT $FN(..., {t} $X, ...) {{ ... }}"} for t in types]
    return [{"focus-metavariable": "$X"}, {"pattern-either": inside}]


PARAM_SOURCE: dict[str, list] = {
    "java": [{"patterns": _typed_params(["String", "CharSequence", "String[]", "Object"])}],
    "csharp": [{"patterns": _typed_params(["string", "String", "Uri", "object"])}],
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
        iteration_exclusion(),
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
JS_LANGS = ("javascript", "typescript")
COMMENT = {"python": "#", "ruby": "#"}

# fixture scaffolds: {SINK_BAD}/{SINK_OK}/{SINK_LOCAL} are rendered sink calls
FIXTURE: dict[str, str] = {
    "java": '''{GATE}public class {CLS} {{
    public void bad(String taint) throws Exception {{
        // ruleid: {RID}
        {SINK_BAD}
    }}

    public void good() throws Exception {{
        // ok: {RID}
        {SINK_OK}
    }}

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {{
        String local = System.getProperty("user.dir");
        // ok: {RID}
        {SINK_LOCAL}
    }}

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {{
        hidden(dto.getValue());
    }}

    private void hidden(String hidden) throws Exception {{
        // ruleid: {RID}
        {SINK_PRIV}
    }}
}}
''',
    "csharp": '''{GATE}using System;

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

    // a value that is not a parameter is outside the audit premise
    public void Local()
    {{
        string local = Environment.MachineName;
        // ok: {RID}
        {SINK_LOCAL}
    }}

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void ViaDto(System.Collections.Generic.KeyValuePair<int, string> dto)
    {{
        Hidden(dto.Value);
    }}

    private void Hidden(string hidden)
    {{
        // ruleid: {RID}
        {SINK_PRIV}
    }}
}}

public static class {CLS}Extensions
{{
    // a private extension method is reached through a receiver (`self.Reach(x)`), which
    // intrafile analysis does not follow: its parameter is caller-supplied
    private static void Reach(this object self, string taint)
    {{
        // ruleid: {RID}
        {SINK_EXT}
    }}
}}
''',
    "python": '''{GATE}def bad(taint):
    # ruleid: {RID}
    {SINK_BAD}


def good():
    # ok: {RID}
    {SINK_OK}
''',
    "javascript": '''{GATE}function bad(taint) {{
  // ruleid: {RID}
  {SINK_BAD}
}}

function good() {{
  // ok: {RID}
  {SINK_OK}
}}

// an iteration-callback parameter is an element of a value already in scope
function iteration() {{
  loadItems().forEach((local) => {{
    // ok: {RID}
    {SINK_LOCAL}
  }});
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
    "ruby": '''{GATE}def bad(taint)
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


# --------------------------------------------------------------------------- gates

def _lang_table(lang: str) -> dict:
    return (GATES.get("languages") or {}).get(lang) or {}


def _expand_tags(tags, table: dict) -> list[str]:
    out: list[str] = []
    for t in tags or []:
        t = str(t)
        t = (table.get("aliases") or {}).get(t, t)
        for g in (table.get("groups") or {}).get(t, [t]):
            if g in (table.get("tags") or {}) and g not in out:
                out.append(g)
    return out


def gate_core(lang: str, keys: list[str]) -> str:
    """The alternation a file must contain; `(?ms)\\A.*<core>.*\\z` is the gate."""
    table = _lang_table(lang)
    tags = table.get("tags") or {}
    if table.get("kind") == "import-or-usage":
        mods = list(dict.fromkeys(tags[k]["modules"] for k in keys))
        usage = list(dict.fromkeys(tags[k]["usage"] for k in keys if tags[k].get("usage")))
        imp = (r"""(?:\bfrom\s*|\brequire\s*\(\s*|\bimport\s*\(?\s*)['"](?:"""
               + "|".join(mods) + r""")['"]""")
        return "(?:" + "|".join([imp] + usage) + ")"
    return "(?:" + "|".join(dict.fromkeys(tags[k]["mention"] for k in keys)) + ")"


# gate regex -> (gate kind/language table identity, tags). Lets sink ownership ask
# whether one gate accepts every file another accepts without comparing regexes.
_GATE_TAGS: dict[str, tuple[int, frozenset[str]]] = {}


def gate_regex(lang: str, keys: list[str]) -> str:
    rx = r"(?ms)\A.*" + gate_core(lang, keys) + r".*\z"
    _GATE_TAGS[rx] = (id(_lang_table(lang)), frozenset(keys))
    return rx


def gate_accepts_all(owner_gate: str, mine: str) -> bool:
    """True when a leaf gated by `owner_gate` is live in every file where a leaf gated by
    `mine` is: the owner is ungated, the gates are the same, or the owner's gate is an
    alternation over a superset of the other gate's tags (same gate table)."""
    if owner_gate in ("", mine):
        return True
    a, b = _GATE_TAGS.get(owner_gate), _GATE_TAGS.get(mine)
    return bool(a and b and a[0] == b[0] and a[1] >= b[1])


def check_gate_examples(gates: dict | None = None) -> list[str]:
    """Run the gate table's self-test (`gate_examples`); -> failure messages."""
    gates = gates or GATES
    bad: list[str] = []
    for lang, tags in (gates.get("gate_examples") or {}).items():
        table = (gates.get("languages") or {}).get(lang) or {}
        for tag, ex in (tags or {}).items():
            if tag not in (table.get("tags") or {}):
                bad.append(f"gate_examples.{lang}.{tag}: no such tag")
                continue
            if not (ex or {}).get("accept") or not (ex or {}).get("reject"):
                bad.append(f"gate_examples.{lang}.{tag}: needs both accept and reject lines")
                continue
            rx = re.compile(gate_regex(lang, [tag]).replace(r"\z", r"\Z"))
            for kind, want in (("accept", True), ("reject", False)):
                for line in ex.get(kind) or []:
                    text = "// header\n" + str(line) + "\nrest();\n"
                    if (rx.search(text) is not None) != want:
                        bad.append(f"gate_examples.{lang}.{tag}: gate does not {kind} "
                                   f"{str(line)!r}")
    return bad


def gate_samples(lang: str, keys: list[str]) -> list[str]:
    table = _lang_table(lang)
    tag = (table.get("tags") or {})[keys[0]]
    if table.get("kind") == "import-or-usage":
        return [f'const vyglGate = require("{tag["sample"]}");']
    return [tag["sample"]]


def resolve_gate(parent: dict, lang: str, pack: str, audit_id: str) -> dict:
    """-> {'kind': 'none', 'reason': str} | {'kind', 'scope', 'resolved_by', 'keys'}."""
    table = _lang_table(lang)
    if not table:
        return {"kind": "none", "reason": f"no gate table for language {lang}"}
    md = parent.get("metadata") or {}
    kind, scope = table.get("kind"), table.get("scope", "source")
    by = keys = None
    # a rule-level exemption is the most specific statement there is: it also covers
    # a rule that lives in a framework pack but whose sinks are all global names
    if audit_id in (table.get("exempt_rules") or {}):
        return {"kind": "none", "reason": " ".join(str(table["exempt_rules"][audit_id]).split())}
    if pack in (table.get("framework_packs") or []):
        by, keys = "pack", _expand_tags([pack], table)
    if not keys and md.get("vygl_audit_gate"):
        g = md["vygl_audit_gate"]
        if isinstance(g, dict) and g.get("kind") == "none":
            return {"kind": "none", "reason": str(g.get("reason", "")).strip()}
        by, keys = "parent", _expand_tags(g if isinstance(g, list) else [g], table)
    if not keys and audit_id in (table.get("rule_tags") or {}):
        by, keys = "rule", _expand_tags(table["rule_tags"][audit_id], table)
    if not keys:
        ignore = set(table.get("ignore_tags") or [])
        tech = [t for t in (md.get("technology") or []) if t not in ignore]
        by, keys = "technology", _expand_tags(tech, table)
    if not keys:
        reason = ((table.get("exempt_rules") or {}).get(audit_id)
                  or (table.get("exempt_packs") or {}).get(pack))
        if reason:
            return {"kind": "none", "reason": " ".join(str(reason).split())}
        if table.get("default_tag"):
            by, keys = "default", [table["default_tag"]]
    if not keys:
        return {"kind": "unresolved"}
    # sinks shared with a second framework (Express `res.download` in a Fastify rule)
    for extra in _expand_tags((table.get("also_tags") or {}).get(audit_id), table):
        if extra not in keys:
            keys.append(extra)
    return {"kind": kind, "scope": scope, "resolved_by": by, "keys": keys}


def gate_clause(lang: str, gate: dict) -> dict:
    return {"pattern-inside": {"pattern-regex": gate_regex(lang, gate["keys"])}}


def is_gate_clause(node) -> bool:
    return (isinstance(node, dict) and isinstance(node.get("pattern-inside"), dict)
            and str(node["pattern-inside"].get("pattern-regex", "")).startswith(r"(?ms)\A.*"))


# ----------------------------------------------------------------- sink leaf model

MV = re.compile(r"\$([A-Z][A-Z0-9_]*)")
MVD = re.compile(r"\$[A-Z_][A-Z0-9_]*")
POSITIVE_KEYS = ("pattern", "pattern-either", "patterns", "pattern-regex")
# a sink whose receiver is a bare metavariable: `$R.m(...)`, `$R.a.m(...)`,
# `$R[...] = v`, `$R.p = v`, `new $R(...)`
FREE_RECV = re.compile(
    r"^(?:await\s+)?(?:(\$[A-Z_][A-Z0-9_]*)(?:\.\$?\w+)*\.\$?\w+\s*(?:<[^()]*>)?\s*\("
    r"|(\$[A-Z_][A-Z0-9_]*)\s*\[.*\]\s*="
    r"|(\$[A-Z_][A-Z0-9_]*)(?:\.\$?\w+)+\s*=[^=]"
    r"|new\s+(\$[A-Z_][A-Z0-9_]*)\s*\()")


def _bound_metavars(items: list) -> set[str]:
    """Metavariables constrained by sibling clauses of a `patterns` block."""
    out: set[str] = set()
    for it in items:
        if not isinstance(it, dict):
            continue
        for k, v in walk([it]):
            if k in ("metavariable-regex", "metavariable-pattern", "metavariable-type",
                     "metavariable-comparison") and isinstance(v, dict):
                out.add(str(v.get("metavariable")))
            elif k == "pattern-inside" and isinstance(v, str):
                out.update(MVD.findall(v))
    return out


def _is_positive(item) -> bool:
    return isinstance(item, dict) and any(k in item for k in POSITIVE_KEYS)


def free_receiver(pattern: str, bound: set[str]) -> str | None:
    m = FREE_RECV.match(pattern.strip())
    if not m:
        return None
    recv = next(g for g in m.groups() if g)
    return None if recv in bound else recv


def _canon(obj) -> str:
    """Stable text of a sink fragment with metavariables renamed in order of use."""
    text = re.sub(r"\s+", " ", yaml.safe_dump(obj, sort_keys=True, width=10000))
    names: dict[str, str] = {}

    def ren(m):
        return names.setdefault(m.group(0), f"$M{len(names)}")
    return MVD.sub(ren, text)


def transform_sinks(sinks: list, fn) -> list:
    """Rebuild a sink tree leaf by leaf.

    `fn(leaf, ctx, bound)` gets a leaf node (`{pattern: ...}` or an opaque block), the
    canonical constraint context it sits in and the metavariables that context binds;
    it returns the replacement node or None to drop the leaf. Containers left without
    a positive pattern are dropped with it.
    """
    def rec(node, ctx: tuple, bound: frozenset):
        if isinstance(node, dict) and set(node) == {"pattern-either"}:
            kids = [rec(c, ctx, bound) for c in node["pattern-either"]]
            kids = [k for k in kids if k is not None]
            return {"pattern-either": kids} if kids else None
        if isinstance(node, dict) and set(node) == {"patterns"}:
            items = node["patterns"]
            pos = [i for i, it in enumerate(items) if _is_positive(it)]
            if len(pos) == 1:
                cons = [it for i, it in enumerate(items) if i != pos[0]]
                # a focus-metavariable changes what is reported, so it is part of the
                # identity; so is every other sibling constraint
                ctx2 = ctx + tuple(sorted(_canon_raw(c) for c in cons))
                bound2 = bound | _bound_metavars(cons)
                new = rec(items[pos[0]], ctx2, frozenset(bound2))
                if new is None:
                    return None
                out = list(items)
                out[pos[0]] = new
                return {"patterns": out}
        return fn(node, ctx, bound)

    out = []
    for item in sinks or []:
        new = rec(item, (), frozenset())
        if new is not None:
            out.append(new)
    return out


def _canon_raw(obj) -> str:
    return re.sub(r"\s+", " ", yaml.safe_dump(obj, sort_keys=True, width=10000))


_ONE_ARG = re.compile(r"^(?P<head>[^()]*)\(\s*(?P<mv>\$[A-Z_][A-Z0-9_]*)\s*(?P<rest>,\s*\.\.\.)?\s*\)$")


_CALLEE = re.compile(r"^(?:await\s+)?(new\s+)?((?:[\w$]+\s*\.\s*)*)([\w$]+)\s*(?:<[^()]*>)?\s*\(")


def _callee(pattern) -> tuple[bool, str] | None:
    """(is constructor, callee name) of a call pattern; None if it is not a plain call
    or its callee name is a metavariable (which could be any name)."""
    if not isinstance(pattern, str) or "\n" in pattern.strip():
        return None
    m = _CALLEE.match(pattern.strip())
    if not m or m.group(3).startswith("$"):
        return None
    return bool(m.group(1)), m.group(3)


def relevant_ctx(leaf, ctx: tuple) -> tuple:
    """Drop sibling `pattern-not`s that can never coincide with this leaf.

    A `pattern-not` removes a match only when it matches the same expression. Inside
    `patterns: [pattern-either: [A(...), B(...)], pattern-not: A("..."), pattern-not:
    B("...")]` the exclusion written for A therefore says nothing about leaf B: a call
    to one literal callee is never a call to another, and a constructor call is never
    a method call. Leaving such exclusions in a leaf's identity would make the same
    leaf look different in every rule that lists different neighbours beside it.
    """
    if not ctx or not (isinstance(leaf, dict) and set(leaf) == {"pattern"}):
        return ctx
    mine = _callee(leaf["pattern"])
    if mine is None:
        return ctx
    out = []
    for raw in ctx:
        m = re.match(r"^pattern-not: (.*)$", raw.strip())   # `raw` is one flattened line
        if m:
            other = _callee(m.group(1).strip().strip("'"))
            if other is not None and other != mine:
                continue
        out.append(raw)
    return tuple(out)


def generalise(leaf, ctx: tuple):
    """`f($A)` / `f($A, ...)` -> (`f(...)`, exact) for an unconstrained plain leaf.

    Without a focus or a constraint on $A a taint sink `f($A, ...)` matches exactly
    the calls `f(...)` matches (a call needs an argument to carry taint), so the two
    spellings are one leaf; `f($A)` is the one-argument subset of it.
    """
    if relevant_ctx(leaf, ctx) or not (isinstance(leaf, dict) and set(leaf) == {"pattern"}):
        return None
    pat = " ".join(str(leaf["pattern"]).split())
    m = _ONE_ARG.match(pat)
    if not m or m.group("mv") in MVD.findall(m.group("head")):
        return None
    return {"pattern": m.group("head") + "(...)"}, bool(m.group("rest"))


def leaf_key(leaf, ctx: tuple) -> str:
    gen = generalise(leaf, ctx)
    if gen and gen[1]:
        leaf = gen[0]
    return _canon({"leaf": leaf, "ctx": list(relevant_ctx(leaf, ctx))})


def wide_key(leaf, ctx: tuple) -> str | None:
    """Key of the any-arguments form of a one-argument leaf (`f($A)` -> `f(...)`)."""
    gen = generalise(leaf, ctx)
    return _canon({"leaf": gen[0], "ctx": []}) if gen and not gen[1] else None


_RECV_CALL = re.compile(r"^(?P<aw>(?:await\s+)?)(?P<recv>\$[A-Z_][A-Z0-9_]*|[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)"
                        r"(?P<rest>(?:\.[A-Za-z_]\w*)*\.\$?\w+\s*\(.*)$", re.S)
_CTX_MVR = re.compile(r"^metavariable-regex: metavariable: (\$[A-Z_][A-Z0-9_]*) regex: (.*?)\s*$")
VYGL_RECV = "$VYGLRECV"


def _ctx_regex(raw: str) -> tuple[str, str] | None:
    """(metavariable, regex) of a flattened `metavariable-regex` constraint."""
    m = _CTX_MVR.match(raw.strip())
    if not m:
        return None
    rx = m.group(2)
    if len(rx) >= 2 and rx[0] == rx[-1] == "'":
        rx = rx[1:-1].replace("''", "'")
    return m.group(1), rx


def receiver_shapes(leaf, ctx: tuple) -> list[tuple[str, str, str | None]]:
    """Views of a call leaf as (shape key, receiver text, receiver regex).

    The shape key is the leaf with its receiver abstracted away and the name
    constraint on that receiver removed, so `fs.readFileSync($P, ...)`,
    `$FS.readFileSync($P, ...)` + regex A and `$FS.readFileSync($P, ...)` + regex B
    share one key and differ only in WHICH receivers they accept. A literal dotted
    receiver gives one view per split point (`fs.promises` | `.readFile(`, `fs` |
    `.promises.readFile(`).
    """
    if not (isinstance(leaf, dict) and set(leaf) == {"pattern"}):
        return []
    pat = " ".join(str(leaf["pattern"]).split())
    m = _RECV_CALL.match(pat)
    if not m:
        return []
    rel = relevant_ctx(leaf, ctx)
    out = []
    recv, rest = m.group("recv"), m.group("rest")
    if recv.startswith("$"):
        if recv in MVD.findall(rest):
            return []
        rx, others = None, []
        for raw in rel:
            c = _ctx_regex(raw)
            if c and c[0] == recv and rx is None:
                rx = c[1]
            else:
                others.append(raw)
        key = _canon({"leaf": {"pattern": m.group("aw") + VYGL_RECV + rest}, "ctx": others})
        out.append((key, recv, rx))
        return out
    parts = (recv + rest.split("(")[0]).split(".")
    tail = rest[len(rest.split("(")[0]):]
    whole = recv + rest.split("(")[0]
    names = whole.split(".")
    for cut in range(len(names) - 1, 0, -1):
        if any(n.startswith("$") for n in names[:cut]):
            continue
        r = ".".join(names[:cut])
        key = _canon({"leaf": {"pattern": m.group("aw") + VYGL_RECV + "." + ".".join(names[cut:]) + tail},
                      "ctx": list(rel)})
        out.append((key, r, r))
    return out


def _regex_complement(rx: str) -> str | None:
    """`^BODY$` -> a regex accepting exactly the strings `^BODY$` rejects."""
    if not (rx.startswith("^") and rx.endswith("$")) or rx.endswith("\\$") or "(?i" in rx:
        return None
    body = re.sub(r"(?<!\\)\((?!\?)", "(?:", rx[1:-1])
    return "^(?!(?:" + body + ")$).*"


def count_leaves(sinks: list) -> int:
    n = 0

    def fn(leaf, ctx, bound):
        nonlocal n
        n += 1
        return leaf
    transform_sinks(sinks, fn)
    return n


FOCUS = "@focus"
GATED = "@gated"


def collect_sink_patterns(rule: dict) -> list[tuple[str, dict[str, str]]]:
    """Every literal sink `pattern:` with the metavariable-regex constraints in scope."""
    out: list[tuple[str, dict[str, str]]] = []

    def rec(node, cons: dict[str, str]):
        if isinstance(node, dict):
            local = dict(cons)
            mvr = node.get("metavariable-regex")
            if isinstance(mvr, dict) and mvr.get("metavariable"):
                local[str(mvr["metavariable"]).lstrip("$")] = str(mvr.get("regex", ""))
            for item in node.get("patterns", []) or []:
                if isinstance(item, dict):
                    mv2 = item.get("metavariable-regex")
                    if isinstance(mv2, dict) and mv2.get("metavariable"):
                        local[str(mv2["metavariable"]).lstrip("$")] = str(mv2.get("regex", ""))
                    if is_gate_clause(item):
                        local[GATED] = "1"
                    if isinstance(item.get("focus-metavariable"), str):
                        # the reported (and therefore tainted) part of the sink
                        local[FOCUS] = item["focus-metavariable"]
            for k, v in node.items():
                if k == "pattern" and isinstance(v, str):
                    out.append((v, local))
                elif k.startswith("pattern-not") or k.startswith("metavariable") \
                        or k == "pattern-inside":
                    continue
                else:
                    rec(v, local)
        elif isinstance(node, list):
            for v in node:
                rec(v, cons)

    rec(rule.get("pattern-sinks") or [], {})
    return out


# ------------------------------------------------------------------ rule building

def _has_plain_leaf(sinks: list, pat: str) -> bool:
    """True if `pat` is a top-level, unconstrained sink leaf of this sink tree."""
    found = False

    def fn(leaf, ctx, bound):
        nonlocal found
        if not ctx and isinstance(leaf, dict) and set(leaf) == {"pattern"} \
                and " ".join(str(leaf["pattern"]).split()) == pat:
            found = True
        return leaf
    transform_sinks(sinks, fn)
    return found


def cwe_families(rule: dict) -> frozenset[str]:
    """Every CWE of the rule, mapped through `cwe_families` of audit_gates.yaml."""
    fam = {str(n): name for name, nums in (GATES.get("cwe_families") or {}).items()
           for n in nums}
    out = set()
    for cwe in (rule.get("metadata") or {}).get("cwe") or []:
        m = re.match(r"CWE-(\d+)", str(cwe))
        if m:
            out.add(fam.get(m.group(1), m.group(1)))
    return frozenset(out)


def primary_cwe(rule: dict) -> str:
    cwe = ((rule.get("metadata") or {}).get("cwe") or [""])[0]
    m = re.match(r"CWE-(\d+)", str(cwe))
    return m.group(1) if m else "?"


class Companion:
    """One audit companion under construction."""

    def __init__(self, parent_path: str, parent: dict, lang: str):
        self.parent_path = parent_path
        self.parent = parent
        self.lang = lang
        rel = os.path.relpath(parent_path, RULES).split(os.sep)
        self.pack = rel[1] if len(rel) >= 3 else ""
        self.id = parent["id"] + "-audit"
        self.stem = os.path.splitext(parent_path)[0] + "-audit"
        self.gate = resolve_gate(parent, lang, self.pack, self.id)
        self.sinks = copy.deepcopy(parent.get("pattern-sinks") or [])
        self.dropped: dict[str, int] = collections.Counter()
        self.adopted: dict[str, list[str]] = {}
        self.widened: dict[str, str] = {}
        self.refined: dict[str, int] = {}
        self.narrowed: dict[str, int] = collections.Counter()
        self.cwes = cwe_families(parent)
        self.gated_leaves = 0
        self.rule: dict | None = None

    # -- ownership -----------------------------------------------------------
    def family(self) -> str:
        return "jsts" if self.lang in JS_LANGS else self.lang

    def leaf_gate(self, leaf, bound) -> str:
        """Effective gate of one leaf ('' = fires in any file of the language)."""
        g = self.gate
        if g["kind"] in ("none", "unresolved"):
            return ""
        if g.get("scope") == "free-receiver-sinks":
            pat = leaf.get("pattern") if isinstance(leaf, dict) else None
            if not (isinstance(pat, str) and free_receiver(pat, set(bound))):
                return ""
        return gate_regex(self.lang, g["keys"])

    def leaf_table(self) -> dict[str, str]:
        out: dict[str, str] = {}

        def fn(leaf, ctx, bound):
            out[leaf_key(leaf, ctx)] = self.leaf_gate(leaf, bound)
            return leaf
        transform_sinks(self.sinks, fn)
        return out

    def covers(self, other: "Companion") -> bool:
        return self.lang == other.lang or (self.lang == "javascript"
                                           and other.lang == "typescript")

    def widen(self, narrow_key: str, wide_leaf: dict) -> None:
        """Replace this companion's one-argument leaf by a sibling's any-arguments form."""
        def fn(leaf, ctx, bound):
            return copy.deepcopy(wide_leaf) if wide_key(leaf, ctx) == narrow_key else leaf
        self.sinks = transform_sinks(self.sinks, fn)

    def wide_table(self) -> dict[str, str]:
        out: dict[str, str] = {}

        def fn(leaf, ctx, bound):
            wk = wide_key(leaf, ctx)
            if wk:
                out[wk] = self.leaf_gate(leaf, bound)
            return leaf
        transform_sinks(self.sinks, fn)
        return out

    def shape_table(self) -> dict[str, list[tuple[str | None, str]]]:
        """shape key -> [(receiver regex or None for any receiver, leaf gate)]."""
        out: dict[str, list] = collections.defaultdict(list)

        def fn(leaf, ctx, bound):
            for key, recv, rx in receiver_shapes(leaf, ctx):
                if recv.startswith("$"):
                    out[key].append((rx, self.leaf_gate(leaf, bound)))
            return leaf
        transform_sinks(self.sinks, fn)
        return out

    def drop_owned(self, owners: list["Companion"]) -> None:
        # an owner whose receiver is later bound to conventional names (receiver_bindings)
        # reports only part of what its unrefined leaf says, so it cannot stand in for a
        # sibling that carries the same leaf unbound
        owners = [o for o in owners if o.covers(self) and o.cwes & self.cwes
                  and not (_lang_table(o.lang).get("receiver_bindings") or {}).get(o.id)]
        tabs = {o.id: (o.leaf_table(), o.wide_table()) for o in owners}
        shapes = {o.id: o.shape_table() for o in owners}
        covers = [(o, [re.compile(rx) for rx in (GATES.get("owner_covers") or {}).get(o.id, [])])
                  for o in owners if o.gate["kind"] == "none"]

        def fn(leaf, ctx, bound):
            key, mine = leaf_key(leaf, ctx), self.leaf_gate(leaf, bound)
            wide = wide_key(leaf, ctx)
            pat = leaf.get("pattern") if isinstance(leaf, dict) and set(leaf) == {"pattern"} \
                else None
            if isinstance(pat, str):
                for o, rxs in covers:
                    # the same calls spelled differently (`fs.$FN(...)` + a name list
                    # against the owner's one leaf per method): declared in owner_covers
                    if any(rx.search(" ".join(pat.split())) for rx in rxs):
                        self.dropped[o.id] += 1
                        return None
            for o in owners:
                tab, wtab = tabs[o.id]
                # the owner reports this leaf (or its any-arguments superset) wherever
                # this companion would
                for k in (key, wide):
                    if k and k in tab and gate_accepts_all(tab[k], mine):
                        self.dropped[o.id] += 1
                        return None
                # the owner has only the one-argument form of this leaf: it takes the
                # wider spelling, so the union is kept and the site is reported once
                if key in wtab and gate_accepts_all(wtab[key], mine) and key not in tab:
                    o.widen(key, leaf)
                    o.widened[key] = self.id
                    tabs[o.id] = (o.leaf_table(), o.wide_table())
                    shapes[o.id] = o.shape_table()
                    self.dropped[o.id] += 1
                    return None
            # The owner reports the same call for a SET of receivers (a name regex on
            # its receiver metavariable, or any receiver). A literal receiver inside
            # that set is the owner's; a receiver metavariable that accepts more than
            # the set keeps only the receivers the owner does not accept.
            exclude: list[tuple[str, str]] = []
            for skey, recv, rx in receiver_shapes(leaf, ctx):
                for o in owners:
                    for orx, ogate in shapes[o.id].get(skey, []):
                        if not gate_accepts_all(ogate, mine):
                            continue
                        if not recv.startswith("$"):
                            try:
                                hit = orx is None or re.search(orx, recv) is not None
                            except re.error:
                                hit = False
                            if hit:
                                self.dropped[o.id] += 1
                                return None
                        elif orx is None:
                            self.dropped[o.id] += 1
                            return None
                        elif orx != rx:
                            comp = _regex_complement(orx)
                            if comp and (recv, comp) not in [(a, b) for a, b, _ in exclude]:
                                exclude.append((recv, comp, o.id))
            if exclude:
                for _recv, _comp, oid in exclude:
                    self.narrowed[oid] += 1
                return {"patterns": [leaf] + [
                    {"metavariable-regex": {"metavariable": r, "regex": c}} for r, c, _ in exclude]}
            return leaf
        self.sinks = transform_sinks(self.sinks, fn)

    # -- final rule ----------------------------------------------------------
    def build(self) -> dict:
        rule, lang, g = self.parent, self.lang, self.gate
        a = copy.deepcopy(rule)
        a["id"] = self.id
        a["severity"] = "WARNING"
        src = copy.deepcopy(PARAM_SOURCE[lang])
        sinks = copy.deepcopy(self.sinks)
        meta_gate: dict
        if g["kind"] == "none":
            meta_gate = {"kind": "none", "reason": g["reason"]}
        elif g.get("scope") == "free-receiver-sinks":
            clause = gate_clause(lang, g)

            def fn(leaf, ctx, bound):
                pat = leaf.get("pattern") if isinstance(leaf, dict) else None
                if isinstance(pat, str) and free_receiver(pat, set(bound)):
                    self.gated_leaves += 1
                    return {"patterns": [leaf, copy.deepcopy(clause)]}
                return leaf
            self.gated_leaves = 0
            sinks = transform_sinks(sinks, fn)
            if self.gated_leaves:
                meta_gate = {"kind": g["kind"], "scope": g["scope"],
                             "resolved_by": g["resolved_by"], "keys": list(g["keys"])}
            else:
                meta_gate = {"kind": "none", "reason": (
                    "no sink leaf has an unconstrained receiver: every sink is a typed, "
                    "static, constructor or name-bound form")}
        else:
            for s in src:
                s["patterns"].append(gate_clause(lang, g))
            meta_gate = {"kind": g["kind"], "scope": g["scope"],
                         "resolved_by": g["resolved_by"], "keys": list(g["keys"])}
        if lang in JS_LANGS:
            sinks = self.refine_js(sinks)
            a["pattern-propagators"] = (copy.deepcopy(rule.get("pattern-propagators") or [])
                                        + [iteration_propagator()])
        a["pattern-sources"] = src
        a["pattern-sinks"] = sinks
        md = a.setdefault("metadata", {})
        md["confidence"] = "LOW"
        md["subcategory"] = ["audit"]
        md["vygl_provenance"] = "net-new"
        md["vygl_audit_tier_of"] = rule["id"]
        md["vygl_audit_gate"] = meta_gate
        if self.dropped:
            md["vygl_audit_sinks_owned_by"] = dict(sorted(self.dropped.items()))
        if self.narrowed:
            md["vygl_audit_sinks_narrowed_against"] = dict(sorted(self.narrowed.items()))
        if self.refined:
            md["vygl_audit_sink_refinements"] = dict(sorted(self.refined.items()))
        if self.widened:
            md["vygl_audit_sinks_widened_for"] = sorted(set(self.widened.values()))
        if self.adopted:
            md["vygl_audit_sinks_adopted"] = dict(sorted(self.adopted.items()))
        a["message"] = (
            "AUDIT TIER (low confidence). " + str(rule.get("message", "")).strip() +
            "\nThe value reaching this sink arrives as a function parameter and is not "
            "validated in this file. Whether it is attacker-controlled depends on the "
            "callers, which intrafile analysis cannot see. Confirm the callers before "
            "acting on this finding."
        )
        self.rule = a
        return a

    def refine_js(self, sinks: list) -> list:
        """Receiver refinements for JavaScript/TypeScript free-receiver call leaves.

        * `receiver_bindings` (audit_gates.yaml): a name constraint on the receiver of
          one companion, for parents whose sink is `$ANY.<common method>(...)`;
        * every other free-receiver call leaf whose first argument could be a function
          literal excludes that shape and the built-in namespaces: `xs.find((x) => ..)`,
          `JSON.parse(s)` and `/re/.exec(s)` are never a query, a parser handle or a
          shell, whatever the method is called.
        """
        table = _lang_table(self.lang)
        bind = (table.get("receiver_bindings") or {}).get(self.id) or {}
        builtin = table.get("builtin_receivers")
        self.refined = collections.Counter()

        def fn(leaf, ctx, bound):
            pat = leaf.get("pattern") if isinstance(leaf, dict) and set(leaf) == {"pattern"} \
                else None
            if not isinstance(pat, str):
                return leaf
            for mv, rx in bind.items():
                if mv in MVD.findall(pat) and mv not in bound:
                    self.refined["receiver-binding"] += 1
                    return {"patterns": [leaf, {"metavariable-regex": {
                        "metavariable": mv, "regex": rx}}]}
            recv = free_receiver(pat, set(bound))
            m = re.match(r"^(?:await\s+)?\$[A-Z_][A-Z0-9_]*(?:\.\$?\w+)*\.\$?\w+\s*\(\s*"
                         r"(\$[A-Z_][A-Z0-9_]*|\.\.\.)\s*[,)]", pat.strip())
            if not recv or not m or not builtin:
                return leaf
            self.refined["builtin-shape"] += 1
            return {"patterns": [
                leaf,
                {"pattern-not": f"{recv}.$VYGLM((...) => ..., ...)"},
                {"pattern-not": f"{recv}.$VYGLM(function (...) {{ ... }}, ...)"},
                {"pattern-not": f"{recv}.$VYGLM(function $VYGLF(...) {{ ... }}, ...)"},
                {"metavariable-regex": {"metavariable": recv,
                                        "regex": f"^(?!(?:{builtin})$)(?!/).*"}},
            ]}
        return transform_sinks(sinks, fn)

    def gated(self) -> bool:
        return (self.rule or {}).get("metadata", {}).get("vygl_audit_gate", {}).get(
            "kind") not in (None, "none")

    def ungated_rule(self) -> dict:
        """The same rule with every gate clause removed (fixture check (c))."""
        def strip(node):
            if isinstance(node, dict):
                if set(node) == {"patterns"}:
                    items = [strip(i) for i in node["patterns"] if not is_gate_clause(i)]
                    if len(items) == 1 and _is_positive(items[0]) and len(node["patterns"]) == 2:
                        return items[0]
                    return {"patterns": items}
                return {k: strip(v) for k, v in node.items()}
            if isinstance(node, list):
                return [strip(v) for v in node if not is_gate_clause(v)]
            return node
        r = copy.deepcopy(self.rule)
        r["pattern-sources"] = strip(r["pattern-sources"])
        r["pattern-sinks"] = strip(r["pattern-sinks"])
        return r

    def dump(self) -> str:
        return yaml.safe_dump({"rules": [self.rule]}, sort_keys=False, width=100,
                              allow_unicode=True)


def build_tier(work: list[tuple[str, dict, str]]) -> tuple[list[Companion], list[str]]:
    """Build companions for (path, parent, lang), applying sink ownership."""
    comps, problems = [], []
    for path, rule, lang in work:
        if lang not in PARAM_SOURCE:
            problems.append(f"SKIP  {rule['id']}: no parameter-source template for {lang}")
            continue
        c = Companion(path, rule, lang)
        if c.gate["kind"] == "unresolved":
            problems.append(
                f"FAIL  {c.id}: no framework gate resolved and no exemption with a reason "
                f"(add the pack/tag to ingest/audit_gates.yaml or an exempt_rules entry)")
            continue
        if c.gate["kind"] == "none" and len(c.gate.get("reason", "")) < 20:
            problems.append(f"FAIL  {c.id}: gate exemption needs a reason")
            continue
        comps.append(c)

    # Sink ownership. Within a language family, companions are ranked (listed owners,
    # then ungated ones, then single-class rules before multi-CWE bundles, then by
    # size); a companion gives up every leaf that an
    # earlier companion sharing one of its CWE families already reports in the same
    # files.
    order = {rid: i for i, rid in enumerate(GATES.get("owners") or [])}
    adopt = GATES.get("owner_adopts") or {}
    families: dict[str, list[Companion]] = collections.defaultdict(list)
    for c in comps:
        families[c.family()].append(c)
    for members in families.values():
        # an ungated owner takes over self-anchored leaves (globals such as
        # `new Function(...)`) that exist only in gated siblings, so gating the
        # siblings does not lose them in files that use no framework
        for c in members:
            for pat in adopt.get(c.id, []):
                donors = [d for d in members if d is not c and c.covers(d)
                          and d.cwes & c.cwes and _has_plain_leaf(d.sinks, pat)]
                if donors and not _has_plain_leaf(c.sinks, pat):
                    c.sinks.append({"pattern": pat})
                    c.adopted[pat] = sorted(d.id for d in donors)
        members.sort(key=lambda c: (
            order.get(c.id, len(order)),
            0 if c.gate["kind"] == "none" else 1,
            0 if c.lang == "javascript" else 1,
            len(c.cwes), -count_leaves(c.sinks), c.id))
        done: list[Companion] = []
        for c in members:
            c.drop_owned(done)
            done.append(c)
    for c in comps:
        c.build()
    return comps, problems


# -------------------------------------------------------------- fixture rendering

# `(fully.qualified.Type $VAR).method(...)` -- the type-anchored receiver form.
TYPED_RECV = re.compile(r"^\(\s*([\w.<>\[\]]+)\s+\$([A-Z][A-Z0-9_]*)\s*\)\.(.+)$")
DECL = {
    "java": "{t} {v} = null;",
    "csharp": "{t} {v} = null;",
    "go": "var {v} {t}",
    "typescript": "let {v}: any;",
}


def mv_name(mv: str, constraints: dict[str, str]) -> str:
    """Concrete identifier for a metavariable, honouring a metavariable-regex."""
    rx = constraints.get(mv)
    if rx:
        m = re.search(r"\(?\^?([A-Za-z_][A-Za-z0-9_]*)", re.sub(r"\(\?[a-z]+\)|\\[bw.]|\.\*|\[[^\]]*\]\??", "", rx))
        if m:
            # a negative constraint (`^(?!(?:JSON|Math)$)`) lists the names the
            # metavariable must NOT take: keep the candidate only if it satisfies
            # the regex it was read from
            try:
                if re.search(rx, m.group(1)):
                    return m.group(1)
            except re.error:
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
    focus = constraints.get(FOCUS)
    if focus and re.search(re.escape(focus) + r"(?![A-Z0-9_])", p):
        # the rule reports $FOCUS, so that is where the tainted value has to be
        p = re.sub(re.escape(focus) + r"(?![A-Z0-9_])", lambda _m: taint, p)
        p = re.sub(r",\s*\.\.\.\s*\)", ")", p)
        p = re.sub(r"\(\s*\.\.\.\s*\)", "()", p)
    p = re.sub(r"\(\s*\.\.\.\s*\)", f"({taint})", p, count=1)
    lit = re.search(r"\(\s*([^()$]*?),\s*\.\.\.\s*\)", p)
    if lit and taint not in p:
        # `f("eval", ...)`: every listed argument is a literal, so the tainted value
        # is one of the arguments the ellipsis stands for
        p = p[:lit.start()] + f"({lit.group(1)}, {taint})" + p[lit.end():]
    p = re.sub(r"\(\s*([^()]*?),\s*\.\.\.\s*\)", lambda mm: f"({mm.group(1)})", p, count=1)
    if "..." in p:
        return None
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


def _indent(lang: str) -> str:
    return {"python": "    ", "javascript": "  ", "typescript": "  ", "ruby": "  ",
            "go": "\t"}.get(lang, "        ")


def _place(lines: list[str], indent: str, marker: str) -> str:
    """Render declaration lines + the call, with the annotation right above the call."""
    if len(lines) == 1:
        return lines[0]
    head = ("\n" + indent).join(lines[:-1])
    return head + "\n" + indent + marker + "\n" + indent + lines[-1]


def scaffold_fixtures(comp: Companion, limit: int = 8):
    """Yield candidate fixtures rendered from the companion's own sink leaves."""
    lang, rid = comp.lang, comp.id
    taint = TAINT_NAME.get(lang, "taint")
    cmt = COMMENT.get(lang, "//")
    gate = ""
    if comp.gated():
        gate = "\n".join(gate_samples(lang, comp.rule["metadata"]["vygl_audit_gate"]["keys"])) + "\n\n"
    cls = "".join(w.capitalize() for w in re.split(r"[^a-zA-Z0-9]", rid.split(".")[-1]) if w)
    seen, n = set(), 0
    inner = _indent(lang) * (2 if lang in JS_LANGS else 1)
    per_leaf = comp.gated() and comp.rule["metadata"]["vygl_audit_gate"]["scope"] \
        == "free-receiver-sinks"
    # with a per-leaf gate only a gated leaf can show the gate working
    pool = [(p, c) for p, c in collect_sink_patterns(comp.rule) if not per_leaf or c.get(GATED)]
    for pat, cons in pool:
        bad = render_sink(pat, lang, taint, cons)
        ok = render_sink(pat, lang, '"safe"', cons)
        loc = render_sink(pat, lang, "local", cons)
        priv = render_sink(pat, lang, "hidden", cons)
        if not bad or not ok or not loc or not priv or tuple(bad) in seen:
            continue
        seen.add(tuple(bad))
        text = FIXTURE[lang].format(
            RID=rid, CLS=cls or "T", GATE=gate,
            SINK_BAD=_place(bad, _indent(lang), "@@ANN@@"),
            SINK_OK=_place(ok, _indent(lang), "@@OKANN@@"),
            SINK_LOCAL=_place(loc, inner if lang in JS_LANGS else _indent(lang), "@@LOCANN@@"),
            SINK_PRIV=_place(priv, _indent(lang), "@@PRIVANN@@"),
            SINK_EXT=_place(bad, _indent(lang), "@@EXTANN@@"))
        # when a declaration was inserted, move the annotation down past it
        for marker, kind in (("@@ANN@@", "ruleid"), ("@@OKANN@@", "ok"), ("@@LOCANN@@", "ok"),
                             ("@@PRIVANN@@", "ruleid"), ("@@EXTANN@@", "ruleid")):
            if marker in text:
                head, _, tail = text.partition(marker)
                ann = f"{cmt} {kind}: {rid}"
                idx = head.rfind(ann)
                eol = head.find("\n", idx)
                start = head.rfind("\n", 0, idx) + 1
                head = head[:start] + head[eol + 1:]
                text = head + ann + tail
        yield text
        n += 1
        if n >= limit:
            return


# ---- JavaScript/TypeScript: re-home the parent fixture's own statements ---------

JS_RESERVED = set("""
await break case catch class const continue debugger default delete do else enum export
extends false finally for function if implements import in instanceof interface let new
null package private protected public return static super switch this throw true try
typeof var void while with yield async of as from get set type any unknown never string
number boolean object undefined NaN Infinity arguments
JSON Object Array String Number Boolean Symbol BigInt Math Date RegExp Error TypeError
RangeError Promise Map Set WeakMap WeakSet Buffer URL URLSearchParams Function Reflect
Proxy Intl console process require module exports global globalThis window document
location navigator localStorage sessionStorage fetch setTimeout setInterval clearTimeout
clearInterval setImmediate queueMicrotask eval parseInt parseFloat isNaN isFinite
encodeURIComponent decodeURIComponent encodeURI decodeURI escape unescape atob btoa
structuredClone AbortController Headers Request Response FormData Blob File TextEncoder
TextDecoder Uint8Array ArrayBuffer __dirname __filename
""".split())
JS_ID = re.compile(r"(?<![.\w$@#])([A-Za-z_$][\w$]*)(?![\w$])(?!\s*:(?!:))")


def _strip_js_strings(s: str) -> str:
    """Blank out string contents; keep `${...}` expressions of template literals."""
    out, i, n = [], 0, len(s)
    while i < n:
        ch = s[i]
        if ch in "'\"":
            j = i + 1
            while j < n and s[j] != ch:
                j += 2 if s[j] == "\\" else 1
            out.append(ch + ch)
            i = j + 1
        elif ch == "`":
            j, depth, buf = i + 1, 0, []
            while j < n and (s[j] != "`" or depth):
                if s[j] == "\\":
                    j += 2
                    continue
                if s.startswith("${", j) and not depth:
                    depth, j = 1, j + 2
                    buf.append(" (")
                    continue
                if depth:
                    depth += s[j] == "{"
                    depth -= s[j] == "}"
                    buf.append(s[j] if depth else ") ")
                j += 1
            out.append("".join(buf))
            i = j + 1
        elif s.startswith("//", i):
            j = s.find("\n", i)
            i = n if j < 0 else j
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def _balance(s: str) -> int:
    t = _strip_js_strings(s)
    return sum(t.count(c) for c in "([{") - sum(t.count(c) for c in ")]}")


def js_preamble(lines: list[str]) -> list[str]:
    """Top-level imports, requires and single-statement declarations of a fixture."""
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if re.match(r"^(import\b|export\s+\*|(const|let|var)\s+[\w${},\s:]+=|require\()", ln):
            stmt, j = ln, i
            while (_balance(stmt) != 0 or (stmt.startswith("import") and "from" not in stmt
                                            and not re.match(r"^import\s+['\"]", stmt))) \
                    and j + 1 < len(lines) and j - i < 12:
                j += 1
                stmt += " " + lines[j].strip()
            flat = _strip_js_strings(stmt)
            if _balance(stmt) == 0 and "=>" not in flat and "function" not in flat \
                    and not re.search(r"\b(req|request|ctx|res|reply)\b\s*[.\[]", flat):
                out.append(stmt if stmt.rstrip().endswith(";") else stmt.rstrip() + ";")
            i = j + 1
        else:
            i += 1
    return out


def js_statements(lines: list[str], parent_id: str, kind: str) -> list[str]:
    """Statements annotated `<kind>: <parent_id>` in the parent's fixture."""
    out = []
    ann = re.compile(r"(?://|/\*|\{/\*)\s*" + kind + r":\s*[\w.\-, ]*" + re.escape(parent_id) + r"(?![\w.-])")
    for i, ln in enumerate(lines):
        if not ann.search(ln):
            continue
        j = i + 1
        while j < len(lines) and lines[j].strip().startswith("//"):
            j += 1
        if j >= len(lines):
            continue
        stmt, k = lines[j].strip(), j
        while _balance(stmt) > 0 and k + 1 < len(lines) and k - j < 14:
            k += 1
            stmt += "\n" + lines[k].rstrip()
        first = stmt.split("\n")[0]
        if _balance(stmt) != 0 or "super" in stmt or not re.match(r"^[A-Za-z_$(\[`!]", first) \
                or re.match(r"^[\w$'\"]+\s*:(?!:)", first) or stmt.rstrip().endswith(",") \
                or re.match(r"^(case|default|else|catch|finally|export|import|class|function|"
                            r"async\s+function|public|private|protected|static|@)\b", first) \
                or re.match(r"^(async\s+)?[\w$]+\s*\([^)]*\)\s*(:\s*[\w<>\[\]|. ]+)?\s*\{", first):
            continue
        if stmt not in out:
            out.append(stmt)
    return out


def js_free_vars(stmt: str, declared: set[str]) -> list[str]:
    flat = _strip_js_strings(stmt)
    own: set[str] = set()
    m = re.match(r"^\s*(?:const|let|var)\s+([^=]+)=", flat)
    if m:
        own.update(re.findall(r"[A-Za-z_$][\w$]*", m.group(1)))
    for m in re.finditer(r"\(([^()]*)\)\s*=>|([A-Za-z_$][\w$]*)\s*=>", flat):
        own.update(re.findall(r"[A-Za-z_$][\w$]*", m.group(1) or m.group(2) or ""))
    for m in re.finditer(r"\bfunction\s*[\w$]*\s*\(([^()]*)\)", flat):
        own.update(re.findall(r"[A-Za-z_$][\w$]*", m.group(1)))
    out = []
    for m in JS_ID.finditer(flat):
        name = m.group(1)
        if name in JS_RESERVED or name in declared or name in own or name in out:
            continue
        out.append(name)
    return out


def js_declared(preamble: list[str]) -> set[str]:
    out: set[str] = set()
    for stmt in preamble:
        flat = _strip_js_strings(stmt)
        m = re.match(r"^\s*(?:const|let|var)\s+([^=]+)=", flat)
        if m:
            out.update(re.findall(r"[A-Za-z_$][\w$]*", m.group(1)))
        m = re.match(r"^\s*import\s+(?:type\s+)?(.*?)\s+from\b", flat)
        if m:
            out.update(re.findall(r"[A-Za-z_$][\w$]*", re.sub(r"\b\w+\s+as\s+", "", m.group(1))))
    return out


def _js_fn(name: str, params: list[str], stmt: str, ann: str | None) -> str:
    body = "\n".join("  " + ln if i else "  " + ln.strip()
                     for i, ln in enumerate(stmt.split("\n")))
    head = f"async function {name}({', '.join(params)}) {{\n"
    return head + (f"  // {ann}\n" if ann else "") + body + "\n}\n"


def _js_iter(name: str, params: list[str], stmt: str, ann: str | None) -> str | None:
    if not 1 <= len(params) <= 4:
        return None
    helper = "forEach" if len(params) <= 3 else "reduce"
    body = "\n".join("    " + ln if i else "    " + ln.strip()
                     for i, ln in enumerate(stmt.split("\n")))
    return (f"async function {name}() {{\n"
            f"  loadItems().{helper}(async ({', '.join(params)}) => {{\n"
            + (f"    // {ann}\n" if ann else "") + body + "\n  });\n}\n")


def _js_iter_param(name: str, params: list[str], stmt: str, ann: str | None) -> str | None:
    """The positive twin of `_js_iter`: a helper library iterates a caller-supplied
    collection, so the callback parameters are elements of a parameter."""
    if not 1 <= len(params) <= 4 or "vyglItems" in params:
        return None
    helper = "forEach" if len(params) <= 3 else "reduce"
    body = "\n".join("    " + ln if i else "    " + ln.strip()
                     for i, ln in enumerate(stmt.split("\n")))
    return (f"async function {name}(vyglItems) {{\n"
            f"  vyglIter.{helper}(vyglItems, async ({', '.join(params)}) => {{\n"
            + (f"    // {ann}\n" if ann else "") + body + "\n  });\n}\n")


def parent_fixture(parent_path: str, lang: str) -> str | None:
    stem = os.path.splitext(parent_path)[0]
    exts = [LANG_EXT[lang]] + [e for e in (".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs")
                                if e != LANG_EXT[lang]]
    for ext in exts:
        if os.path.isfile(stem + ext):
            return stem + ext
    return None


# ------------------------------------------------------------------- verification

PARSE_ERRORS = "@parse-errors"


def engine_scan(rule_text: str, files: dict[str, str],
                engine: str | None = None) -> dict[str, set[int]] | None:
    """Run the production engine (or `engine`); -> {file name: finding start lines},
    None on error."""
    flags = (["--taint-intrafile", "--x-ignore-semgrepignore-files"] if engine is None
             else ["--metrics", "off"])
    engine = engine or ENGINE
    with tempfile.TemporaryDirectory(prefix="vygl-audit-") as td:
        rpath = os.path.join(td, "rule.yaml")
        with open(rpath, "w", encoding="utf-8") as f:
            f.write(rule_text)
        tdir = os.path.join(td, "t")
        os.mkdir(tdir)
        for name, text in files.items():
            with open(os.path.join(tdir, name), "w", encoding="utf-8") as f:
                f.write(text)
        try:
            p = subprocess.run(
                [engine, "scan", "--json", "--no-strict", "--no-git-ignore",
                 "--timeout", "30", "--jobs", "1", "--config", rpath, tdir] + flags,
                capture_output=True, text=True, timeout=300)
            data = json.loads(p.stdout or "{}")
        except Exception:  # noqa: BLE001 - reported by the caller
            return None
        if "results" not in data:
            return None
        out: dict[str, set[int]] = {n: set() for n in files}
        for r in data["results"]:
            out.setdefault(os.path.basename(r["path"]), set()).add(r["start"]["line"])
        # a file the engine could only partly parse proves nothing either way
        out[PARSE_ERRORS] = {os.path.basename(str(e.get("path", ""))) for e in data.get("errors") or []
                             if "yntax error" in str(e.get("message", "")) or
                             "PartialParsing" in str(e.get("type", ""))}
        return out


def _dump(rule: dict) -> str:
    return yaml.safe_dump({"rules": [rule]}, sort_keys=False, width=100, allow_unicode=True)


def gate_off(text: str, comp: Companion) -> str:
    """The fixture with every line carrying gate evidence blanked."""
    core = re.compile(gate_core(comp.lang, comp.rule["metadata"]["vygl_audit_gate"]["keys"]),
                      re.M)
    cmt = COMMENT.get(comp.lang, "//")
    out = []
    for ln in text.split("\n"):
        code = ln.split(cmt + " ruleid:")[0].split(cmt + " ok:")[0]
        out.append("" if core.search(code) and code.strip() else ln)
    return "\n".join(out)


def verify(comp: Companion, text: str) -> tuple[bool, str]:
    """Checks (a), (b), (c) of the module docstring."""
    ext = LANG_EXT[comp.lang]
    name = "fixture" + ext
    got = engine_scan(_dump(comp.rule), {name: text})
    if got is None:
        return False, "engine error"
    if name in got[PARSE_ERRORS]:
        return False, "fixture does not parse cleanly"
    lines = got[name]
    src = text.splitlines()
    want = {i + 2 for i, l in enumerate(src) if "ruleid:" in l}
    forbid = {i + 2 for i, l in enumerate(src) if re.search(r"(?<!rule)\bok:", l)}
    if not want:
        return False, "fixture has no positive"
    if want - lines:
        return False, f"rule did not fire on annotated line(s) {sorted(want - lines)}"
    if lines - want:
        kind = "negative case" if lines & forbid else "unannotated"
        return False, f"rule fired on {kind} line(s) {sorted(lines - want)}"
    # The fixture is tested in CI by the fixture engine (`semgrep --test`), which reads
    # some patterns differently from the production engine: it must agree line for line.
    if FIXTURE_ENGINE and shutil.which(FIXTURE_ENGINE):
        alt = engine_scan(_dump(comp.rule), {name: text}, FIXTURE_ENGINE)
        if alt is None:
            return False, f"{FIXTURE_ENGINE} could not run the rule on the fixture"
        if alt[name] != want:
            return False, (f"{FIXTURE_ENGINE} disagrees with the fixture: missed "
                           f"{sorted(want - alt[name])}, extra {sorted(alt[name] - want)}")
    if not comp.gated():
        return True, f"ok ({len(lines)} finding(s); ungated: {comp.rule['metadata']['vygl_audit_gate']['reason'][:40]}...)"
    off = gate_off(text, comp)
    if off == text:
        return False, "fixture has no line carrying the gate evidence"
    got = engine_scan(_dump(comp.rule), {name: off})
    if got is None:
        return False, "engine error (gate-off run)"
    if got[name]:
        return False, f"rule fired without the gate evidence (lines {sorted(got[name])})"
    got = engine_scan(_dump(comp.ungated_rule()), {name: off})
    live = bool(got and got[name])
    return True, (f"ok ({len(lines)} finding(s); gate "
                  f"{'live' if live else 'inseparable from the sink binding'})")


def js_fixture(comp: Companion) -> tuple[str | None, str]:
    """Fixture built from the parent fixture's own annotated statements."""
    pf = parent_fixture(comp.parent_path, comp.lang)
    if not pf:
        return None, "parent has no fixture"
    lines = open(pf, encoding="utf-8").read().splitlines()
    pid, rid = comp.parent["id"], comp.id
    pre = js_preamble(lines)
    if comp.gated():
        keys = comp.rule["metadata"]["vygl_audit_gate"]["keys"]
        if not re.search(gate_core(comp.lang, keys), "\n".join(pre), re.M):
            pre = gate_samples(comp.lang, keys) + pre
    declared = js_declared(pre)
    bads = js_statements(lines, pid, "ruleid")[:10]
    oks = js_statements(lines, pid, "ok")[:8]
    if not bads:
        return None, "no re-homable ruleid statement in the parent fixture"
    head = "\n".join(pre) + "\n\n" if pre else ""
    ext = LANG_EXT[comp.lang]
    probes, meta = {}, {}
    for kind, stmts in (("bad", bads), ("ok", oks)):
        for i, stmt in enumerate(stmts):
            params = js_free_vars(stmt, declared)
            if not params:
                continue
            name = f"{kind}{i}{ext}"
            probes[name] = head + _js_fn("f", params, stmt, None)
            meta[name] = (stmt, params, head.count("\n") + 2)
    if not any(n.startswith("bad") for n in probes):
        return None, "no ruleid statement with a free variable"
    got = engine_scan(_dump(comp.rule), probes)
    if got is None:
        return None, "engine error (probe run)"
    broken = got[PARSE_ERRORS]
    good_bad = [meta[n] for n in sorted(probes) if n.startswith("bad")
                and got[n] == {meta[n][2]} and n not in broken][:2]
    good_ok = [meta[n] for n in sorted(probes) if n.startswith("ok") and not got[n]
               and n not in broken][:2]
    if not good_bad:
        return None, "the companion fires on none of the parent's ruleid statements"
    parts = [f"// Generated by ingest/gen_audit_tier.py from {os.path.basename(pf)}: the parent's own\n"
             f"// annotated statements, re-homed in functions whose parameters are the\n"
             f"// statement's free variables (the audit premise). Do not edit by hand.\n",
             head]
    for i, (stmt, params, _) in enumerate(good_bad):
        parts.append(_js_fn(f"bad{i + 1}", params, stmt, f"ruleid: {rid}") + "\n")
    for i, (stmt, params, _) in enumerate(good_ok):
        parts.append(_js_fn(f"good{i + 1}", params, stmt, f"ok: {rid}") + "\n")
    base = "".join(parts)
    stmt, params, _ = good_bad[0]
    it = _js_iter("iteration", params, stmt, f"ok: {rid}")
    candidates = []
    if it:
        note = ("// an iteration-callback parameter is an element of a value "
                "already in scope,\n// not a value handed in by an unseen caller\n")
        twin = _js_iter_param("iterationOverParameter", params, stmt, f"ruleid: {rid}")
        if twin:
            candidates.append(base + note + it + "\n// ...unless the collection itself is a "
                              "parameter (here iterated by a helper library)\n" + twin)
        candidates.append(base + note + it)
    candidates.append(base.rstrip("\n") + "\n")
    why = ""
    for text in candidates:
        if not good_ok and "ok:" not in text:
            continue
        ok, why = verify(comp, text)
        if ok:
            return text, why
    return None, why or "no negative case available"


def make_fixture(comp: Companion) -> tuple[str | None, str]:
    """-> (fixture text, verdict). Hand-written fixture, parent statements, scaffold."""
    hand = os.path.join(HAND_FIXTURES, os.path.relpath(comp.stem, RULES) + LANG_EXT[comp.lang])
    if os.path.isfile(hand):
        text = open(hand, encoding="utf-8").read()
        ok, why = verify(comp, text)
        return (text, "hand-written: " + why) if ok else (None, "hand-written fixture: " + why)
    reasons = []
    if comp.lang in JS_LANGS:
        text, why = js_fixture(comp)
        if text:
            return text, "parent statements: " + why
        reasons.append("parent statements: " + why)
    for text in scaffold_fixtures(comp):
        ok, why = verify(comp, text)
        if ok:
            return text, "scaffold: " + why
        reasons.append("scaffold: " + why)
    if len(reasons) <= (1 if comp.lang in JS_LANGS else 0):
        reasons.append("no renderable sink (hand-write ingest/audit_fixtures/"
                       + os.path.relpath(comp.stem, RULES) + LANG_EXT[comp.lang] + ")")
    return None, "; ".join(dict.fromkeys(reasons))[:600]


# --------------------------------------------------------------------------- CLI

def load_rules(path: str):
    try:
        data = yaml.safe_load(open(path, encoding="utf-8", errors="ignore"))
    except yaml.YAMLError:
        return
    for rule in (data or {}).get("rules", []) or []:
        if isinstance(rule, dict):
            langs = rule.get("languages") or []
            yield path, rule, (langs[0] if langs else "")


def candidates(lang_filter: str | None):
    for dp, _d, fs in os.walk(RULES):
        for fn in sorted(fs):
            if not fn.endswith((".yml", ".yaml")) or fn.endswith("-audit.yaml"):
                continue
            for path, rule, lang in load_rules(os.path.join(dp, fn)):
                if rule.get("mode") != "taint" or lang not in PARAM_SOURCE:
                    continue
                if lang_filter and lang != lang_filter:
                    continue
                if not is_anchored(rule):
                    continue
                yield path, rule, lang


def existing_companions(lang_filter: str | None):
    """Parents of the companions already in the tree (what --regen rebuilds)."""
    for dp, _d, fs in sorted(os.walk(RULES)):
        for fn in sorted(fs):
            if not fn.endswith("-audit.yaml"):
                continue
            apath = os.path.join(dp, fn)
            for _p, arule, lang in load_rules(apath):
                of = (arule.get("metadata") or {}).get("vygl_audit_tier_of")
                if not of or (lang_filter and lang != lang_filter):
                    continue
                ppath = apath[:-len("-audit.yaml")] + ".yaml"
                hit = [r for _pp, r, _l in load_rules(ppath) if r.get("id") == of] \
                    if os.path.isfile(ppath) else []
                yield apath, (ppath, hit[0], lang) if hit else None
    # Companions that are not emitted because every sink leaf they would carry is
    # owned by a sibling (`retired` in audit_gates.yaml). They stay part of the tier:
    # ownership, adoption and widening are computed with them, so a rebuild gives the
    # same owners whether or not their files exist, and a retired companion comes
    # back by itself as soon as its parent gains a sink nobody else reports.
    for rel in GATES.get("retired") or {}:
        ppath = os.path.join(REPO, rel)
        apath = ppath[:-len(".yaml")] + "-audit.yaml"
        if os.path.isfile(apath) or not os.path.isfile(ppath):
            continue
        for _pp, rule, lang in load_rules(ppath):
            if rule.get("mode") == "taint" and (not lang_filter or lang == lang_filter):
                yield apath, (ppath, rule, lang)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("targets", nargs="*", help="specific parent rule YAMLs")
    ap.add_argument("--lang")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--regen", action="store_true",
                    help="rebuild the companions that already exist in the tree")
    ap.add_argument("--all", action="store_true",
                    help="every anchored taint rule, not only existing companions")
    ap.add_argument("--check", action="store_true",
                    help="report companions whose YAML differs from what the generator "
                         "would write (no engine run, exit 1 on drift)")
    ap.add_argument("--write", action="store_true", help="commit files (default: dry run)")
    ap.add_argument("--only", help="regex on companion id: write/verify only these "
                                   "(ownership is still computed over the whole tier)")
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--report", help="write a JSON report of every decision")
    args = ap.parse_args()

    if args.list:
        c = collections.Counter(lang for _p, _r, lang in candidates(args.lang))
        for lang, n in c.most_common():
            print(f"{lang:<12}{n:>5} anchored taint rules")
        print(f"{'TOTAL':<12}{sum(c.values()):>5}")
        return 0

    orphans: list[str] = []
    # ownership is a property of the whole tier, so the tier is always built whole
    tier = []
    for apath, w in existing_companions(None):
        if w is None:
            orphans.append(apath)
        else:
            tier.append(w)
    if args.all:
        have = {w[1]["id"] for w in tier}
        tier += [w for w in candidates(None) if w[1]["id"] not in have]
    selected: set[str] | None = None
    if args.targets:
        selected = set()
        have = {w[1]["id"] for w in tier}
        for t in args.targets:
            for w in load_rules(os.path.abspath(t)):
                selected.add(w[1]["id"] + "-audit")
                if w[1]["id"] not in have:
                    tier.append(w)
    elif not (args.regen or args.all):
        ap.error("give parent rule files, --regen or --all")

    comps, problems = build_tier(tier)
    problems += ["FAIL  " + m for m in check_gate_examples()]
    for o in orphans:
        problems.append(f"FAIL  {os.path.relpath(o, REPO)}: parent rule not found")
    work = [c for c in comps
            if (selected is None or c.id in selected)
            and (not args.lang or c.lang == args.lang)
            and (not args.only or re.search(args.only, c.id))]
    if args.limit:
        work = work[:args.limit]

    report = []
    if args.check:
        drift = 0
        for c in work:
            ypath = c.stem + ".yaml"
            empty = not c.rule["pattern-sinks"]
            have = open(ypath, encoding="utf-8").read() if os.path.isfile(ypath) else None
            if empty and have is None:
                continue
            if empty or have != c.dump():
                drift += 1
                print(f"DRIFT {c.id}: " + ("should not exist (no sink of its own)" if empty
                                           else "differs from generator output"))
        for p in problems:
            print(p)
        print(f"\n{len(work)} checked, {drift} drifted, {len(problems)} problem(s)")
        return 1 if drift or problems else 0

    made = skipped = failed = removed = 0

    def one(c: Companion):
        if not c.rule["pattern-sinks"]:
            return c, None, "every sink leaf is owned by " + ", ".join(sorted(c.dropped))
        text, why = make_fixture(c)
        return c, text, why

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as ex:
        for c, text, why in ex.map(one, work):
            ypath, fpath = c.stem + ".yaml", c.stem + LANG_EXT[c.lang]
            rec = {"id": c.id, "file": os.path.relpath(ypath, REPO),
                   "gate": c.rule["metadata"]["vygl_audit_gate"],
                   "sinks_kept": count_leaves(c.sinks), "sinks_dropped": dict(c.dropped)}
            if not c.rule["pattern-sinks"]:
                rec["status"] = "not-emitted"
                rec["why"] = why
                print(f"{'REMOVE' if args.write else 'WOULD-REMOVE'} {c.id}: {why}")
                if os.path.relpath(c.parent_path, REPO) not in (GATES.get("retired") or {}):
                    problems.append(
                        f"FAIL  {c.id}: not emitted but not listed under `retired` in "
                        f"ingest/audit_gates.yaml (record the parent path and the reason)")
                if args.write:
                    for p in (ypath, fpath):
                        if os.path.isfile(p):
                            os.remove(p)
                removed += 1
            elif text is None:
                rec["status"] = "failed"
                rec["why"] = why
                print(f"FAIL  {c.id}: {why}")
                failed += 1
            else:
                rec["status"] = "written" if args.write else "dry"
                rec["why"] = why
                if args.write:
                    with open(ypath, "w", encoding="utf-8") as f:
                        f.write(c.dump())
                    with open(fpath, "w", encoding="utf-8") as f:
                        f.write(text)
                print(f"{'WROTE' if args.write else 'DRY  '} {c.id}: {why}")
                made += 1
            report.append(rec)
    for p in problems:
        print(p)
        skipped += p.startswith("SKIP")
        failed += p.startswith("FAIL")
    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=1)
    print(f"\n{made} generated, {removed} not emitted (no sink of their own), "
          f"{skipped} skipped, {failed} failed verification"
          f"{'' if args.write else '  (dry run — pass --write to commit)'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
