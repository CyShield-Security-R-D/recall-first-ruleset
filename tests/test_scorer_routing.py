"""The CVE scorer must scan each target with every rule the engine would apply to it.

In production the whole ruleset runs over a file and the engine decides which rules apply
from each rule's `languages`. The scorer instead builds a per-language rule set
(`Side.config_for`). On 2026-11-22 the two differed: TypeScript targets got only
`rules/typescript/`, while JavaScript rules (which the engine also runs on TypeScript files)
live in `rules/javascript/`. Every ruleset was under-scored on TypeScript cases.

This test derives the required directories from the rules themselves, so a new language
folder or a rule declaring an extra language cannot silently fall out of the scorer again.
"""
from __future__ import annotations

import pathlib

import pytest
import yaml

from vygl_rules import engine as E
from vygl_rules.eval import cve

REPO = pathlib.Path(__file__).resolve().parents[1]

# Which declared rule languages the engine runs on a target of each scorer language.
# opengrep and semgrep run javascript rules on TypeScript files (verified 2026-11-22 on
# opengrep 1.25.0 and semgrep 1.173.0); the reverse is not true.
EXTRA_APPLIES = {"typescript": {"javascript", "js"}}


def _declared(root: pathlib.Path) -> dict[pathlib.Path, set[str]]:
    """top-level rule directory -> normalised languages its rules declare"""
    out: dict[pathlib.Path, set[str]] = {}
    for p in root.rglob("*.y*ml"):
        if len(p.relative_to(root).parts) < 2:
            continue  # a top-level file is not a rule directory
        try:
            doc = yaml.safe_load(p.read_text(encoding="utf-8", errors="replace")) or {}
        except yaml.YAMLError:
            continue
        if not isinstance(doc, dict):
            continue
        top = root / p.relative_to(root).parts[0]
        for r in doc.get("rules") or []:
            for lang in r.get("languages") or []:
                lang = str(lang).lower()
                out.setdefault(top, set()).add(E.LANG_ALIASES.get(lang, lang))
    return out


def _check(root: pathlib.Path) -> list[str]:
    side = cve.Side("check", engine=None, config_root=str(root), options=None)
    declared = _declared(root)
    problems = []
    for lang in sorted(set(E.EXT_LANG.values())):
        applies = {lang} | EXTRA_APPLIES.get(lang, set()) | E.ANY_LANGUAGE
        need = {d for d, langs in declared.items() if langs & applies}
        have = {pathlib.Path(p) for p in side.config_for(lang).paths}
        missing = sorted(str(d.relative_to(root)) for d in need - have)
        if missing:
            problems.append(f"{lang} targets are not scanned with rules in: {', '.join(missing)}")
    return problems


def test_vygl_rules_reach_every_target_language():
    assert _check(REPO / "rules") == []


@pytest.mark.skipif(not (REPO / "vendor/semgrep-rules").is_dir(), reason="semgrep-rules not fetched")
def test_semgrep_rules_reach_every_target_language():
    assert _check(REPO / "vendor/semgrep-rules") == []
