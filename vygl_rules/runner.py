"""High-level operations shared by the CLI and any agent-protocol wrapper.

discover -> inspect -> scan -> normalise -> collect evidence -> assess ->
validate repair -> export. Every record these functions return has been
validated against its contract; a violation raises rather than emitting an
unchecked record.
"""
from __future__ import annotations

import os
from dataclasses import dataclass

from . import contracts
from . import engine as E
from .assess import assess
from .discover import discover
from .evidence import SKIP_DIRS, Budget, collect
from .knowledge import KnowledgeBase
from .normalize import normalize
from .packs import Pack
from .providers import Provider


@dataclass
class Selection:
    rule_ids: list[str]
    rule_paths: list[str]          # repo-relative
    statuses: dict[str, str]
    pack: Pack | None


def select(root: str, kb: KnowledgeBase, pack_id: str | None = None,
           rule_ids: list[str] | None = None) -> Selection:
    """Rules from a pack, or explicit rule ids (catalog rules need no spec)."""
    if pack_id:
        pack = Pack.load(root, pack_id, kb)
        ids = pack.rule_ids()
        if rule_ids:
            unknown = set(rule_ids) - set(ids)
            if unknown:
                raise ValueError(f"not in pack {pack_id}: {sorted(unknown)}")
            ids = [r for r in ids if r in rule_ids]
        paths = [kb.spec_for_rule(r).doc["rule"] for r in ids]
        return Selection(ids, paths, {r: pack.status_of(r) for r in ids}, pack)
    if not rule_ids:
        raise ValueError("choose a pack (--pack) or rules (--rules)")
    paths = []
    for rid in rule_ids:
        spec = kb.spec_for_rule(rid)
        if spec:
            paths.append(spec.doc["rule"])
            continue
        parts = rid.split(".")
        cand = os.path.join("rules", *parts[1:-1], parts[-1] + ".yaml")
        if not os.path.isfile(os.path.join(root, cand)):
            raise ValueError(f"no rule file for {rid}")
        paths.append(cand)
    return Selection(list(rule_ids), paths, {}, None)


def discover_rules(root: str, target: str, kb: KnowledgeBase, sel: Selection) -> dict:
    return discover(target, kb, sel.rule_ids, sel.statuses)


def inspect_rule(root: str, kb: KnowledgeBase, rule_id: str) -> dict:
    spec = kb.spec_for_rule(rule_id)
    if spec is None:
        raise ValueError(f"no specification for {rule_id}")
    rule = kb.rule(spec.doc["rule"])
    cls = kb.classes[spec.cls]
    return {"schema": "vygl.inspection/1", "rule": {
        "id": rule.id, "path": rule.path, "sha256": rule.sha256, "severity": rule.severity,
        "author_confidence": rule.confidence, "cwe": rule.cwe, "message": rule.doc["message"],
        "references": rule.metadata.get("references", [])},
        "spec": {"path": spec.path, "sha256": spec.sha256,
                 "knowledge_sha256": spec.knowledge_sha256, **spec.doc},
        "class": cls}


def _targets(target_root: str, langs: set[str]) -> list[str]:
    out = []
    for dp, dirs, names in os.walk(target_root, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
        for n in sorted(names):
            if E.lang_of(n) in langs:
                out.append(os.path.join(dp, n))
    return out


def scan(root: str, target_root: str, kb: KnowledgeBase, sel: Selection,
         engine_name: str = "opengrep", cache_dir: str | None = None,
         options: E.ScanOptions | None = None, timeout: int = 1800,
         paths: list[str] | None = None) -> dict:
    """Scan ``target_root`` (or only ``paths`` under it, relative to it; analysis is
    intra-file, so restricting targets does not change what a file's scan reports)."""
    eng = E.identify_engine(engine_name)
    options = options or E.ScanOptions(taint_intrafile=eng.is_opengrep)
    rules = {}
    for rid, p in zip(sel.rule_ids, sel.rule_paths):
        r = kb.rule(p)
        if r is None:
            raise ValueError(f"cannot read rule {p}")
        rules[rid] = r
    cfg = E.ConfigSet.from_paths([os.path.join(root, p) for p in sel.rule_paths])
    langs = E.covered_languages({E.LANG_ALIASES.get(lang, lang) for r in rules.values()
                                 for lang in r.languages})
    targets = _targets(target_root, langs)
    if paths is not None:
        want = {os.path.normpath(p) for p in paths}
        targets = [t for t in targets if os.path.relpath(t, target_root) in want]
    recs = E.scan(eng, cfg, targets, options, E.ScanCache(cache_dir), timeout)
    problems = []
    for t, rec in sorted(recs.items()):
        if rec["status"] in (E.FAILED, E.MISSING, E.PARTIAL):
            problems.append(f"{os.path.relpath(t, target_root)}: {rec['status']} (" + "; ".join(
                d["kind"] for d in rec["diagnostics"]) + ")")
    health = sorted({i for rec in recs.values() for d in rec.get("config_diagnostics") or []
                     if d["kind"] in ("rules-unloadable", "rules-skipped")
                     for i in d.get("rule_ids") or []})
    if health:
        problems.append(f"rules not loaded by {eng.name}: {health}")
    flags = [a for a in options.argv(eng) if a in ("--taint-intrafile",)]
    ident = sel.pack.identity() if sel.pack else None
    findings = normalize(recs, os.path.realpath(target_root), kb, rules, ident, sel.statuses,
                         flags)
    for f in findings:
        contracts.validate(f, "vygl.finding/1")
    return {"schema": "vygl.scan-result/1", "root": os.path.realpath(target_root),
            "pack": ident, "rules": sel.rule_ids,
            "engine": {**eng.as_dict(), "flags": flags, "options": options.key()},
            "config": {"sha256": cfg.sha256, "rule_count": cfg.rule_count},
            "targets": E.status_counts(recs.values()), "scan_problems": problems,
            "complete": not problems, "findings": findings}


def evidence_for(scan_result: dict, kb: KnowledgeBase, strategy: str = "rule-directed",
                 finding_ids: list[str] | None = None, budget: Budget | None = None) -> dict:
    out = {}
    for f in scan_result["findings"]:
        if finding_ids and f["id"] not in finding_ids:
            continue
        spec = kb.spec_for_rule(f["rule"]["id"])
        b = collect(f, spec.doc if spec else None, scan_result["root"], strategy,
                    Budget(**budget.__dict__) if budget else None)
        contracts.validate(b, "vygl.evidence/1")
        out[f["id"]] = b
    return out


def assess_all(scan_result: dict, bundles: dict, kb: KnowledgeBase,
               provider: Provider | None = None, prompt: str = "structured.v1",
               cache_dir: str | None = None) -> dict:
    out = {}
    for f in scan_result["findings"]:
        b = bundles.get(f["id"])
        if b is None:
            continue
        a = assess(f, b, kb, provider, prompt, cache_dir)
        contracts.validate(a, "vygl.assessment/1")
        out[f["id"]] = a
    return out
