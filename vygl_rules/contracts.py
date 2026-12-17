"""Versioned JSON Schemas for knowledge, packs and runtime records.

Schemas are package data (vygl_rules/contracts/*.schema.json). Structural
validity is necessary but not sufficient: cross-record references (a spec naming
a class condition, an assessment citing an evidence item) are checked by the
loaders in knowledge.py and assess.py, which reject dangling references.
"""
from __future__ import annotations

import json
import os
from functools import lru_cache

import jsonschema

CONTRACT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contracts")

SCHEMAS = {
    "vygl.knowledge.class/1": "knowledge-class.v1.schema.json",
    "vygl.spec/1": "spec.v1.schema.json",
    "vygl.pack/1": "pack.v1.schema.json",
    "vygl.finding/1": "finding.v1.schema.json",
    "vygl.evidence/1": "evidence.v1.schema.json",
    "vygl.assessment/1": "assessment.v1.schema.json",
    "vygl.repair-validation/1": "repair-validation.v1.schema.json",
    "vygl.eval-cases/1": "eval-cases.v1.schema.json",
    "vygl.eval-config/1": "eval-config.v1.schema.json",
}
# The contracts a pack's meaning depends on; packs.py digests exactly these, so an
# evaluation-only contract change does not alter any pack identity.
PACK_CONTRACTS = ("vygl.knowledge.class/1", "vygl.spec/1", "vygl.pack/1", "vygl.finding/1",
                  "vygl.evidence/1", "vygl.assessment/1", "vygl.repair-validation/1")


class ContractError(ValueError):
    pass


@lru_cache(maxsize=None)
def schema(name: str) -> dict:
    fn = SCHEMAS.get(name)
    if not fn:
        raise ContractError(f"unknown contract {name!r}")
    with open(os.path.join(CONTRACT_DIR, fn), encoding="utf-8") as f:
        return json.load(f)


def errors(doc: dict, name: str | None = None) -> list[str]:
    """Schema violations of ``doc`` (by its own ``schema`` field unless given)."""
    name = name or (doc.get("schema") if isinstance(doc, dict) else None)
    if not name:
        return ["document has no 'schema' field"]
    try:
        sch = schema(name)
    except ContractError as e:
        return [str(e)]
    v = jsonschema.Draft202012Validator(sch)
    out = []
    for err in sorted(v.iter_errors(doc), key=lambda e: list(e.absolute_path)):
        where = "/".join(str(p) for p in err.absolute_path) or "(root)"
        out.append(f"{where}: {err.message}")
    return out


def validate(doc: dict, name: str | None = None) -> None:
    errs = errors(doc, name)
    if errs:
        raise ContractError("; ".join(errs[:10]))


def contract_files() -> list[str]:
    """The pack-relevant contract files (see PACK_CONTRACTS)."""
    return sorted(os.path.join(CONTRACT_DIR, SCHEMAS[n]) for n in PACK_CONTRACTS)
