#!/usr/bin/env python3
"""Lint vygl-rules YAML files.

The structural checks here are a deliberate, literal port of Vygl's
`_validate_rule` (api/src/vigil_api/services/rule_parser.py) and the engine's
inline validator (shared/src/vigil_shared/engines/opengrep.py). A rule that
fails either of those is *silently dropped* at seed/scan time, so we fail loudly
here instead. On top of the structural contract we enforce vygl-rules naming,
metadata, and fixture-pairing conventions (see docs/RULE-SCHEMA.md).

Usage:
    python ingest/lint.py [rules_dir]   # default: ./rules
Exit code 0 = clean, 1 = at least one error.
"""

from __future__ import annotations

import os
import re
import sys

import yaml

# --- The exact per-language directory names Vygl's engine recognizes.
# Source: EXT_TO_LANG in shared/src/vigil_shared/engines/opengrep.py. Using any
# other directory name disables the engine's per-language fast path.
VALID_LANGS = {
    "python", "javascript", "typescript", "java", "go", "ruby", "php",
    "csharp", "rust", "swift", "kotlin", "scala", "c", "cpp", "solidity",
}

# Fixture extensions accepted for each language dir (reverse of EXT_TO_LANG).
LANG_EXTS = {
    "python": {".py"}, "javascript": {".js"}, "typescript": {".ts", ".tsx"},
    "java": {".java"}, "go": {".go"}, "ruby": {".rb"}, "php": {".php"},
    "csharp": {".cs"}, "rust": {".rs"}, "swift": {".swift"}, "kotlin": {".kt"},
    "scala": {".scala"}, "c": {".c"}, "cpp": {".cpp", ".cc", ".cxx", ".hpp"},
    "solidity": {".sol"},
}

# --- Structural contract (mirrors _validate_rule) ---
PATTERN_FIELDS = {"pattern", "patterns", "pattern-either", "pattern-regex"}
TAINT_FIELDS = {"pattern-sources", "pattern-sinks"}
REQUIRED_FIELDS = {"id", "languages", "message", "severity"}
LIST_FIELDS = ("patterns", "pattern-either", "pattern-sources",
               "pattern-sinks", "pattern-propagators")

VALID_SEVERITIES = {"ERROR", "WARNING", "INFO"}
VALID_CONFIDENCE = {"HIGH", "MEDIUM", "LOW"}
VALID_PROVENANCE = {"net-new", "vendored"}

ID_RE = re.compile(r"^vygl\.([a-z0-9_]+)\.([a-z0-9_-]+)\.([a-z0-9_-]+)$")


def has_none_recursive(obj) -> bool:
    """Mirror of rule_parser._has_none_recursive."""
    if obj is None:
        return True
    if isinstance(obj, dict):
        return any(has_none_recursive(v) for v in obj.values())
    if isinstance(obj, list):
        return any(has_none_recursive(v) for v in obj)
    return False


def validate_structural(r: dict) -> str | None:
    """Literal port of rule_parser._validate_rule. Returns error or None."""
    for field in REQUIRED_FIELDS:
        if field not in r or not r[field]:
            return f"missing {field}"

    langs = r.get("languages")
    if not isinstance(langs, list) or len(langs) == 0:
        return "languages must be a non-empty list"

    has_pattern = any(k in r and r[k] is not None for k in PATTERN_FIELDS)
    is_taint = r.get("mode") == "taint" and all(
        k in r and r[k] is not None for k in TAINT_FIELDS
    )
    if not has_pattern and not is_taint:
        return "no pattern field and not a taint-mode rule"

    for field in LIST_FIELDS:
        val = r.get(field)
        if val is not None and not isinstance(val, list):
            return f"{field} must be a list, got {type(val).__name__}"

    if has_none_recursive(r):
        return "contains null values (a bare 'key:' parses to null — fill it in)"

    return None


def find_fixture(yaml_path: str, lang: str) -> str | None:
    stem = os.path.splitext(os.path.basename(yaml_path))[0]
    parent = os.path.dirname(yaml_path)
    for ext in LANG_EXTS.get(lang, set()):
        cand = os.path.join(parent, stem + ext)
        if os.path.isfile(cand):
            return cand
    return None


def annotation_counts(fixture_path: str, rule_id: str) -> tuple[int, int]:
    """Count `ruleid:`/`ok:` annotations naming this rule in the fixture."""
    rule_pat = re.compile(r"\bruleid:\s*(.+)$")
    ok_pat = re.compile(r"\bok:\s*(.+)$")
    rid = ok = 0
    try:
        with open(fixture_path, encoding="utf-8", errors="ignore") as f:
            for line in f:
                m = rule_pat.search(line)
                if m and rule_id in m.group(1):
                    rid += 1
                m = ok_pat.search(line)
                if m and rule_id in m.group(1):
                    ok += 1
    except OSError:
        pass
    return rid, ok


# --- Unanchored taint-source detector ---------------------------------------
# A taint source is "unanchored" when its leaf pattern is rooted at a *free*
# metavariable member/subscript (`$X.$F`, `$REQ.body`, `$CTX.query.$F`) and
# nothing in the enclosing AND-scope constrains that root — so taint mode
# degenerates into "sink present" matching. See docs/RULE-SCHEMA.md §taint and
# docs/INTERNAL-REVIEW-2026-07-02.md §B1. Warning-tier: never fails CI.
MV_CONSTRAINT_KEYS = {"metavariable-regex", "metavariable-pattern",
                      "metavariable-type", "metavariable-comparison"}
# PHP superglobals are literal tokens, not metavariables — `$_GET[$K]` matches
# only $_GET, so it is NOT a catch-all. Without this, all of rules/php flags.
PHP_SUPERGLOBALS = {"_GET", "_POST", "_REQUEST", "_COOKIE", "_SERVER",
                    "_FILES", "_SESSION", "_ENV", "GLOBALS"}
_ROOT_RE = re.compile(r"^\(?\$([A-Z_][A-Z_0-9]*)\)?\s*(\.|\[)")
_CATCH_ALL_MEMBER_RE = re.compile(r"^\.\$[A-Z_][A-Z_0-9]*(?![\w(])")
_CATCH_ALL_SUB_RE = re.compile(r"^\[\s*(\.\.\.|\$[A-Z_][A-Z_0-9]*)\s*\]")


def _contains_inside(node) -> bool:
    """True if a `pattern-inside` appears anywhere in the subtree."""
    if isinstance(node, dict):
        if "pattern-inside" in node:
            return True
        return any(_contains_inside(v) for v in node.values())
    if isinstance(node, list):
        return any(_contains_inside(v) for v in node)
    return False


def _collect_mvs(node, out: set) -> None:
    """Collect metavariables constrained by metavariable-* clauses in subtree."""
    if isinstance(node, dict):
        for k in MV_CONSTRAINT_KEYS:
            v = node.get(k)
            if isinstance(v, dict) and v.get("metavariable"):
                out.add(v["metavariable"])
        for v in node.values():
            _collect_mvs(v, out)
    elif isinstance(node, list):
        for v in node:
            _collect_mvs(v, out)


def _classify_leaf(pat: str, has_inside: bool, mvs: set, lang: str):
    s = pat.strip()
    if s.startswith("await "):
        s = s[len("await "):].strip()
    m = _ROOT_RE.match(s)
    if not m:
        return None
    root = m.group(1)
    if lang == "php" and root in PHP_SUPERGLOBALS:
        return None
    if has_inside or ("$" + root) in mvs:
        return None
    # inline typed-parameter binding, e.g. (HttpServletRequest $REQ)
    if re.search(r"\(\s*[\w.<>\[\]]+\s+\$" + re.escape(root) + r"\s*\)", s):
        return None
    rest = s[m.end() - 1:]
    tier = ("CATCH_ALL_FREE_MEMBER"
            if _CATCH_ALL_MEMBER_RE.match(rest) or _CATCH_ALL_SUB_RE.match(rest)
            else "UNANCHORED_NAMED_MEMBER")
    return {"pattern": s, "root": "$" + root, "tier": tier}


def _walk_sources(node, has_inside: bool, mvs: set, lang: str, out: list) -> None:
    if isinstance(node, dict):
        if isinstance(node.get("patterns"), list):
            # AND-scope: any sibling clause carrying a pattern-inside (even nested
            # under a pattern-either of handler contexts, as express/koa do) or a
            # metavariable-* constrains every leaf in this scope.
            hi = has_inside or any(_contains_inside(it) for it in node["patterns"])
            cm = set(mvs)
            for it in node["patterns"]:
                _collect_mvs(it, cm)
            for it in node["patterns"]:
                _walk_sources(it, hi, cm, lang, out)
        if isinstance(node.get("pattern-either"), list):
            # OR: alternatives inherit the scope unchanged.
            for it in node["pattern-either"]:
                _walk_sources(it, has_inside, mvs, lang, out)
        if isinstance(node.get("pattern"), str):
            f = _classify_leaf(node["pattern"], has_inside, mvs, lang)
            if f:
                out.append(f)
    elif isinstance(node, list):
        for it in node:
            _walk_sources(it, has_inside, mvs, lang, out)


def check_unanchored_sources(rule: dict, lang: str) -> list:
    """Return de-duped unanchored-source flags for a taint rule (else [])."""
    if rule.get("mode") != "taint":
        return []
    if rule.get("metadata", {}) and "unanchored-source" in (
            rule.get("metadata", {}).get("vygl_lint_allow") or []):
        return []  # explicit escape hatch (requires vygl_lint_note)
    out: list = []
    for entry in rule.get("pattern-sources") or []:
        _walk_sources(entry, False, set(), lang, out)
    seen, uniq = set(), []
    for f in out:
        key = (f["pattern"], f["tier"])
        if key not in seen:
            seen.add(key)
            uniq.append(f)
    return uniq


# --- Generated audit tier (ingest/gen_audit_tier.py) -------------------------
# A companion replaces its parent's framework-anchored source with "any parameter
# of the enclosing function", so the only thing left that ties it to its framework
# is the file-level gate. A generated companion must therefore either carry a gate
# clause (`pattern-inside: {pattern-regex: (?ms)\A.*<evidence>.*\z}`) where its
# metadata says the gate is, with a fixture that shows the evidence, or declare
# `vygl_audit_gate: {kind: none, reason: ...}` with a real reason.
AUDIT_GATE_KINDS = {"import-or-usage", "mention"}
AUDIT_GATE_SCOPES = {"source": ("pattern-sources",),
                     "free-receiver-sinks": ("pattern-sinks",)}
_GATE_PREFIX = r"(?ms)\A.*"


def _gate_clauses(node, out: list) -> None:
    if isinstance(node, dict):
        inside = node.get("pattern-inside")
        if isinstance(inside, dict):
            rx = inside.get("pattern-regex")
            if isinstance(rx, str) and rx.startswith(_GATE_PREFIX):
                out.append(rx)
        for v in node.values():
            _gate_clauses(v, out)
    elif isinstance(node, list):
        for v in node:
            _gate_clauses(v, out)


def check_audit_tier(rule: dict, fixture: str | None) -> list[str]:
    """Contract errors for a generated audit companion (else [])."""
    meta = rule.get("metadata") if isinstance(rule.get("metadata"), dict) else {}
    if not meta.get("vygl_audit_tier_of"):
        return []
    errs = []
    if meta.get("confidence") != "LOW":
        errs.append("audit companion must have metadata.confidence LOW")
    if "audit" not in (meta.get("subcategory") or []):
        errs.append("audit companion must list `audit` in metadata.subcategory")
    gate = meta.get("vygl_audit_gate")
    found: dict[str, list] = {}
    for key in ("pattern-sources", "pattern-sinks"):
        found[key] = []
        _gate_clauses(rule.get(key) or [], found[key])
    if not isinstance(gate, dict) or "kind" not in gate:
        errs.append("audit companion has neither a framework gate nor a reasoned "
                    "exemption (metadata.vygl_audit_gate missing; regenerate with "
                    "ingest/gen_audit_tier.py)")
        return errs
    if gate["kind"] == "none":
        if len(str(gate.get("reason") or "").strip()) < 20:
            errs.append("metadata.vygl_audit_gate {kind: none} needs a reason "
                        "(why the sinks are self-anchored)")
        return errs
    if gate["kind"] not in AUDIT_GATE_KINDS:
        errs.append(f"metadata.vygl_audit_gate.kind {gate['kind']!r} is not one of "
                    f"{sorted(AUDIT_GATE_KINDS)} or none")
        return errs
    where = AUDIT_GATE_SCOPES.get(gate.get("scope"))
    if where is None:
        errs.append(f"metadata.vygl_audit_gate.scope {gate.get('scope')!r} is not one of "
                    f"{sorted(AUDIT_GATE_SCOPES)}")
        return errs
    if not gate.get("keys"):
        errs.append("metadata.vygl_audit_gate.keys must name the gate tags")
    clauses = [rx for key in where for rx in found[key]]
    if not clauses:
        errs.append(f"metadata.vygl_audit_gate says the rule is gated ({gate.get('scope')}) "
                    f"but {'/'.join(where)} carries no file-level gate clause")
        return errs
    if gate.get("scope") == "source":
        # every source alternative must be gated, or the ungated one defeats the rest
        for i, src in enumerate(rule.get("pattern-sources") or []):
            got: list = []
            _gate_clauses(src, got)
            if not got:
                errs.append(f"pattern-sources[{i}] is not gated")
    if fixture:
        try:
            text = open(fixture, encoding="utf-8", errors="ignore").read()
        except OSError:
            text = ""
        ok = False
        for rx in set(clauses):
            try:
                ok = ok or re.search(rx.replace("\\z", "\\Z"), text) is not None
            except re.error:
                ok = True  # engine-only regex syntax: the generator's check stands
        if not ok:
            errs.append("fixture shows no evidence for the framework gate, so its "
                        "`ruleid:` cannot be exercising the gated rule")
    return errs


def check_audit_gate_examples() -> list[str]:
    """Run `gate_examples` of ingest/audit_gates.yaml (the gate table's self-test)."""
    here = os.path.dirname(os.path.abspath(__file__))
    if not os.path.isfile(os.path.join(here, "audit_gates.yaml")):
        return []
    sys.path.insert(0, here)
    try:
        import gen_audit_tier
        return [f"ingest/audit_gates.yaml: {m}" for m in gen_audit_tier.check_gate_examples()]
    except Exception as exc:  # noqa: BLE001 - a broken gate table is a lint error
        return [f"ingest/audit_gates.yaml: gate self-test could not run ({exc})"]
    finally:
        sys.path.remove(here)


def lint_file(path: str, rules_root: str, errors: list, warnings: list,
              worklist: list | None = None) -> None:
    rel = os.path.relpath(path, rules_root)
    parts = rel.split(os.sep)
    # rules/<lang>/<category>/<name>.yaml  -> parts[0] is <lang>
    dir_lang = parts[0] if len(parts) >= 2 else None

    try:
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        errors.append(f"{rel}: YAML parse error: {e}")
        return

    if not isinstance(data, dict) or not isinstance(data.get("rules"), list):
        errors.append(f"{rel}: top-level must be a mapping with a non-empty `rules:` list")
        return

    if len(data["rules"]) != 1:
        errors.append(f"{rel}: exactly one rule per file (found {len(data['rules'])})")

    for r in data["rules"]:
        if not isinstance(r, dict):
            errors.append(f"{rel}: each rule must be a mapping")
            continue

        struct_err = validate_structural(r)
        if struct_err:
            errors.append(f"{rel}: {struct_err}")
            continue  # downstream checks assume a structurally valid rule

        rid = r["id"]

        # severity enum
        if r["severity"] not in VALID_SEVERITIES:
            errors.append(f"{rel}: severity must be ERROR/WARNING/INFO, got {r['severity']!r}")

        # id format + lang segment + dir agreement
        m = ID_RE.match(rid)
        if not m:
            errors.append(f"{rel}: id {rid!r} must match vygl.<lang>.<category>.<name>")
        else:
            id_lang = m.group(1)
            if id_lang not in VALID_LANGS:
                errors.append(f"{rel}: id language segment {id_lang!r} not a valid engine language")
            if dir_lang and id_lang != dir_lang:
                errors.append(f"{rel}: id language {id_lang!r} != directory {dir_lang!r}")

        if dir_lang and dir_lang not in VALID_LANGS:
            errors.append(f"{rel}: directory {dir_lang!r} is not a valid engine language dir")

        # metadata block
        meta = r.get("metadata")
        if not isinstance(meta, dict):
            errors.append(f"{rel}: missing metadata block")
        else:
            cwe = meta.get("cwe")
            if not isinstance(cwe, list) or not cwe:
                errors.append(f"{rel}: metadata.cwe must be a non-empty list")
            elif not all(isinstance(c, str) and c.startswith("CWE-") for c in cwe):
                errors.append(f"{rel}: metadata.cwe entries must be 'CWE-NNN: title' strings")

            owasp = meta.get("owasp")
            if not isinstance(owasp, list) or not owasp:
                errors.append(f"{rel}: metadata.owasp must be a non-empty list")

            spec_ptr = meta.get("vygl_spec")
            if spec_ptr is not None:
                # spec paths are relative to the checkout, whatever subtree is linted
                repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                if not isinstance(spec_ptr, str) or not os.path.isfile(
                        os.path.join(repo_root, spec_ptr)):
                    errors.append(f"{rel}: metadata.vygl_spec {spec_ptr!r} does not name an "
                                  "existing knowledge/specs file")

            conf = meta.get("confidence")
            if conf not in VALID_CONFIDENCE:
                errors.append(f"{rel}: metadata.confidence must be HIGH/MEDIUM/LOW, got {conf!r}")

            prov = meta.get("vygl_provenance")
            if prov not in VALID_PROVENANCE:
                errors.append(f"{rel}: metadata.vygl_provenance must be net-new/vendored, got {prov!r}")
            elif prov == "vendored":
                for k in ("vygl_source", "vygl_source_id", "vygl_license"):
                    if not meta.get(k):
                        errors.append(f"{rel}: vendored rule missing metadata.{k}")

        # fixture pairing + annotations
        if dir_lang in VALID_LANGS:
            fixture = find_fixture(path, dir_lang)
            if not fixture:
                exts = "/".join(sorted(LANG_EXTS.get(dir_lang, set())))
                errors.append(f"{rel}: no paired test fixture (expected {exts} beside the rule)")
            elif ID_RE.match(rid):
                n_rid, n_ok = annotation_counts(fixture, rid)
                if n_rid == 0:
                    errors.append(f"{rel}: fixture has no `ruleid: {rid}` annotation (need ≥1 true positive)")
                if n_ok == 0:
                    warnings.append(f"{rel}: fixture has no `ok: {rid}` annotation (add a true negative)")

        # generated audit tier: framework gate or reasoned exemption
        if dir_lang in VALID_LANGS:
            for msg in check_audit_tier(r, find_fixture(path, dir_lang)):
                errors.append(f"{rel}: {msg}")

        # unanchored taint-source detector (error-tier since the Wave-2 backlog
        # hit 0; the vygl_lint_allow escape hatch exempts genuinely-unanchorable
        # sources — see check_unanchored_sources + docs/RULE-SCHEMA.md).
        if dir_lang in VALID_LANGS:
            flags = check_unanchored_sources(r, dir_lang)
            if flags:
                roots = ", ".join(sorted({f["root"] for f in flags}))
                errors.append(
                    f"{rel}: unanchored taint source(s) rooted at free "
                    f"metavariable ({roots}) — add pattern-inside / "
                    f"metavariable-* on the root, or set "
                    f"metadata.vygl_lint_allow: [unanchored-source] + vygl_lint_note")
                if worklist is not None:
                    meta = r.get("metadata") if isinstance(r.get("metadata"), dict) else {}
                    allow = meta.get("vygl_lint_allow") or []
                    worklist.append({
                        "path": rel,
                        "rule_id": rid,
                        "language": dir_lang,
                        "pack": "/".join(parts[:2]) if len(parts) >= 2 else dir_lang,
                        "severity": r.get("severity"),
                        "confidence": (meta.get("confidence") if isinstance(meta, dict) else None),
                        "tier": ("CATCH_ALL_FREE_MEMBER"
                                 if any(f["tier"] == "CATCH_ALL_FREE_MEMBER" for f in flags)
                                 else "UNANCHORED_NAMED_MEMBER"),
                        "offending_sources": flags,
                        "allowlisted": "unanchored-source" in allow,
                    })


def main() -> int:
    args = [a for a in sys.argv[1:]]
    worklist_path = None
    if "--worklist" in args:
        i = args.index("--worklist")
        worklist_path = args[i + 1] if i + 1 < len(args) else "benchmark/unanchored_worklist.json"
        del args[i:i + 2 if worklist_path and i + 1 < len(args) else i + 1]
    rules_root = args[0] if args else "rules"
    if not os.path.isdir(rules_root):
        print(f"error: rules dir not found: {rules_root}", file=sys.stderr)
        return 1

    errors: list[str] = []
    warnings: list[str] = []
    worklist: list = [] if worklist_path else None
    n_files = 0

    for root, dirs, files in os.walk(rules_root):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for fname in sorted(files):
            if fname.endswith((".yaml", ".yml")):
                n_files += 1
                lint_file(os.path.join(root, fname), rules_root, errors,
                          warnings, worklist)

    # the audit tier's gate table carries its own accept/reject examples
    errors.extend(check_audit_gate_examples())

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")

    if worklist_path is not None:
        import json
        worklist.sort(key=lambda e: (e["language"], e["pack"], e["path"]))
        catch_all = sum(1 for e in worklist if e["tier"] == "CATCH_ALL_FREE_MEMBER")
        doc = {
            "detector": "unanchored-taint-source/v1",
            "totals": {"flagged": len(worklist), "catch_all": catch_all,
                       "named": len(worklist) - catch_all},
            "rules": worklist,
        }
        with open(worklist_path, "w", encoding="utf-8") as f:
            json.dump(doc, f, indent=2)
            f.write("\n")
        print(f"\nwrote worklist: {worklist_path} "
              f"({len(worklist)} flagged, {catch_all} catch-all)")

    n_unanchored = sum(1 for w in warnings if "unanchored taint source" in w)
    print(f"\nlinted {n_files} rule file(s): {len(errors)} error(s), "
          f"{len(warnings)} warning(s) ({n_unanchored} unanchored-source)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
