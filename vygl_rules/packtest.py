"""`vygl-rules pack test`: run every pack rule's semantic tests on each declared engine
mode and check its repair examples, then write the pack's validation record.

The record (packs/<id>/validation.json) is tied to the pack digest; `pack check`
refuses a 'reviewed' label unless a passing record exists for the current digest.
An engine that is declared but not installed makes the run fail rather than pass
silently.
"""
from __future__ import annotations

import datetime as _dt
import os

from . import engine as E
from . import semantic
from .packs import VALIDATION_SCHEMA, Pack
from .repair import check_example


def run_pack_tests(root: str, pack: Pack, engines: dict[str, str] | None = None,
                   only: list[str] | None = None) -> dict:
    """engines: optional {engine name: executable} overrides; only: a subset of rule ids
    (a subset result is never a validation record for the pack)."""
    engines = engines or {}
    idents: dict[str, E.EngineIdentity | None] = {}
    rules: dict[str, dict] = {}
    unknown = sorted(set(only or []) - set(pack.rule_ids()))
    if unknown:
        raise ValueError(f"not in pack {pack.id}: {unknown}")
    for rid in pack.rule_ids():
        if only and rid not in only:
            continue
        spec = pack.kb.spec_for_rule(rid)
        res = {"ok": True, "problems": [], "semantic": [], "examples": []}
        rules[rid] = res
        if spec is None:
            res["ok"] = False
            res["problems"].append("no spec")
            continue
        tests = spec.doc["tests"]
        files = [os.path.join(root, f) for f in [tests["fixture"]] + list(
            tests.get("semantic") or []) + list(tests.get("probes") or [])]
        for mode in spec.doc["engine"]["modes"]:
            name = mode["engine"]
            if name not in idents:
                try:
                    idents[name] = E.identify_engine(engines.get(name, name))
                except FileNotFoundError:
                    idents[name] = None
            eng = idents[name]
            if eng is None:
                res["semantic"].append({"engine": name, "status": "error",
                                        "detail": "engine not installed"})
                res["problems"].append(f"{name} not installed")
                res["ok"] = False
                continue
            opts = E.ScanOptions(taint_intrafile="--taint-intrafile" in mode["flags"])
            results = semantic.run(os.path.join(root, spec.doc["rule"]), files, eng, opts)
            status = "pass" if all(r["status"] == "pass" for r in results) else "fail"
            entry = {"engine": name, "version": eng.version, "declared_version": mode["version"],
                     "flags": mode["flags"], "status": status,
                     "files": [{"file": os.path.relpath(r["file"], root), "status": r["status"],
                                "counts": r["counts"], "problems": r["problems"]}
                               for r in results]}
            if eng.version != mode["version"]:
                entry["note"] = (f"ran {eng.version}; the spec declares {mode['version']}")
            res["semantic"].append(entry)
            if status != "pass":
                res["ok"] = False
                res["problems"] += [f"{name}: {os.path.basename(r['file'])}: {p}"
                                    for r in results for p in r["problems"]]
        for ex in spec.doc["repair"]["examples"]:
            chk = check_example(root, spec.doc, ex)
            res["examples"].append(chk)
            if not chk["ok"]:
                res["ok"] = False
                res["problems"].append(f"example {ex['id']}: {chk['detail']}")
    return {"schema": VALIDATION_SCHEMA, "pack_ref": pack.identity()["ref"],
            "pack_digest": pack.digest(),
            "created": _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat(),
            "engines": {n: (i.as_dict() if i else None) for n, i in idents.items()},
            "rules": rules}
