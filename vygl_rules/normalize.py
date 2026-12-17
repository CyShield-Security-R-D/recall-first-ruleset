"""Engine results -> vygl.finding/1 records.

A finding records observed facts and the identity of everything that produced
them: rule bytes, spec, pack, engine, and the scanned file's content digest. It
carries the spec's observation statement and, per class condition, only what the
*match itself* establishes (``rule-match`` basis). Everything else is left for
evidence collection and assessment.
"""
from __future__ import annotations

import os

from . import engine as E
from .hashing import digest
from .knowledge import KnowledgeBase


def _range(loc: dict, root: str, text: str | None = None) -> dict:
    path = loc.get("path", "")
    rel = os.path.relpath(os.path.abspath(path), root) if path else ""
    out = {"path": rel.replace(os.sep, "/"), "start": int((loc.get("start") or {}).get("line", 1)),
           "end": int((loc.get("end") or {}).get("line", (loc.get("start") or {}).get("line", 1)))}
    if text is not None:
        out["text"] = text[:500]
    return out


def _flatten_trace(node, root: str, steps: list) -> dict | None:
    """Return the innermost sink location; append call hops and intermediates."""
    if not isinstance(node, list) or len(node) != 2:
        return None
    kind, body = node
    if kind == "CliLoc":
        loc, content = body
        return _range(loc, root, content)
    if kind == "CliCall":
        (call_loc, call_text), inter, inner = body
        steps.append(_range(call_loc, root, f"call {call_text}"))
        for iv in inter or []:
            steps.append(_range(iv["location"], root, iv.get("content")))
        return _flatten_trace(inner, root, steps)
    return None


def flow_of(result: dict, root: str) -> dict | None:
    tr = (result.get("extra") or {}).get("dataflow_trace")
    if not tr:
        return None
    steps: list = []
    src = _flatten_trace(tr.get("taint_source"), root, steps) if tr.get("taint_source") else None
    for iv in tr.get("intermediate_vars") or []:
        steps.append(_range(iv["location"], root, iv.get("content")))
    sink = _flatten_trace(tr.get("taint_sink"), root, steps) if tr.get("taint_sink") else None
    out: dict = {"steps": steps}
    if src:
        out["source"] = src
    if sink:
        out["sink"] = sink
    return out


def bindings_of(result: dict) -> dict:
    out = {}
    for name, mv in ((result.get("extra") or {}).get("metavars") or {}).items():
        text = mv.get("abstract_content", "")
        b = {"text": str(text)[:300], "start": int((mv.get("start") or {}).get("line", 0)),
             "end": int((mv.get("end") or {}).get("line", 0))}
        pv = mv.get("propagated_value")
        if pv and pv.get("svalue_abstract_content"):
            b["text"] += f"  [value: {str(pv['svalue_abstract_content'])[:200]}]"
        out[name] = b
    return out


def rule_id_of(check_id: str, known: list[str]) -> str:
    """Engines prefix check ids with config path segments; map back to the rule id."""
    for rid in known:
        if check_id == rid or check_id.endswith("." + rid):
            return rid
    return check_id


def normalize(records: dict[str, dict], root: str, kb: KnowledgeBase,
              rules_by_id: dict, pack_ident: dict | None = None,
              pack_status: dict | None = None, engine_flags: list[str] | None = None) -> list[dict]:
    """Build finding records from scan records (only ok/partial scans have findings)."""
    findings, seen = [], set()
    known = sorted(rules_by_id, key=len, reverse=True)
    for rec in records.values():
        if rec["status"] not in (E.OK, E.PARTIAL):
            continue
        src_path = rec["target"]["path"]
        rel = os.path.relpath(src_path, root).replace(os.sep, "/")
        for r in rec["findings"]:
            rid = rule_id_of(r.get("check_id", ""), known)
            rule = rules_by_id.get(rid)
            spec = kb.spec_for_rule(rid)
            md = (r.get("extra") or {}).get("metadata") or {}
            loc = _range({"path": src_path, "start": r.get("start"), "end": r.get("end")}, root,
                         (r.get("extra") or {}).get("lines", ""))
            fid = "f-" + digest([rid, spec.sha256 if spec else None, rel,
                                 rec["target"]["sha256"], r.get("start"), r.get("end")])[:16]
            # Engines can report one match several times (e.g. once per sink pattern that
            # binds it). Same rule, file content and range = same finding: keep one, so ids
            # stay unique keys for evidence, assessments and SARIF.
            if fid in seen:
                continue
            seen.add(fid)
            conds = []
            if spec:
                for c in spec.doc["conditions"]:
                    est = c["on_match"]
                    conds.append({"ref": c["ref"],
                                  "status": {"established": "established",
                                             "partially-established": "partially-established",
                                             "not-established": "unresolved"}[est],
                                  "basis": "rule-match" if est != "not-established" else "none",
                                  "note": c["note"]})
            f = {
                "schema": "vygl.finding/1", "id": fid,
                "rule": {
                    "id": rid,
                    "severity": (rule.severity if rule else r.get("extra", {}).get("severity"))
                    or "WARNING",
                    "author_confidence": (rule.confidence if rule else md.get("confidence"))
                    or "LOW",
                    "cwe": [str(x) for x in (md.get("cwe") or [])] if isinstance(
                        md.get("cwe"), list) else [str(md.get("cwe"))] if md.get("cwe") else [],
                    "message": str((r.get("extra") or {}).get("message", ""))[:2000],
                    "rule_sha256": rule.sha256 if rule else "",
                    "spec": ({"id": spec.id, "revision": spec.doc["revision"],
                              "sha256": spec.sha256} if spec else None),
                    "pack": ({**pack_ident, "status": (pack_status or {}).get(rid, "experimental")}
                             if pack_ident and rid in (pack_status or {}) else None),
                },
                "engine": {"name": rec["engine"]["name"], "version": rec["engine"]["version"],
                           "sha256": rec["engine"]["sha256"], "flags": list(engine_flags or [])},
                "source": {"path": rel, "sha256": rec["target"]["sha256"],
                           "language": rec["target"]["language"]},
                "location": loc,
                "bindings": bindings_of(r),
                "flow": flow_of(r, root),
                "observation": (spec.doc["observation"]["statement"] if spec
                                else str((r.get("extra") or {}).get("message", ""))[:2000]),
                "conditions": conds,
                "scan": {"status": rec["status"],
                         "diagnostics": [d["message"][:200] for d in rec.get("diagnostics", [])]},
            }
            if f["rule"]["pack"] is None:
                f["rule"]["pack"] = None
            findings.append(f)
    findings.sort(key=lambda f: (f["source"]["path"], f["location"]["start"], f["rule"]["id"]))
    return findings
