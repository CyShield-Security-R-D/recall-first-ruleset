"""Semantic tests: annotated test files checked on each declared engine mode.

``semgrep --test`` only runs one engine and one fixture per rule. The reviewed
pack needs expectations checked on the production mode (opengrep
--taint-intrafile) as well as the reference engine, over several files, with
engine-specific expectations where the engines legitimately differ.

Annotation grammar (in a comment on the line(s) directly above the code line):

    ruleid: <id>              must be reported, every engine
    ok: <id>                  must not be reported, every engine
    ruleid(<engine>): <id>    must be reported on <engine> (overrides the above)
    ok(<engine>): <id>        must not be reported on <engine>
    todoruleid: <id>          documented false negative: not reported today
    todook: <id>              documented false positive: reported today

A "todo" expectation that stops holding is reported as ``stale-limitation`` and
fails the run: the spec's limitation list must then be updated, so documented
limitations never silently drift from behaviour. Every finding must land on a line
annotated ``ruleid`` or ``todook`` for that rule; anything else is unexpected.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass

from . import engine as E

_ANN = re.compile(r"(?:#|//|/\*|\*)\s*(todoruleid|todook|ruleid|ok)(?:\(([a-z]+)\))?:\s*"
                  r"([\w.\-]+(?:\s*,\s*[\w.\-]+)*)")


@dataclass
class Expectation:
    line: int
    rule: str
    kind: str              # ruleid | ok | todoruleid | todook
    engine: str | None     # None = all engines


def parse_annotations(path: str) -> list[Expectation]:
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    out, pending = [], []
    for i, text in enumerate(lines, 1):
        m = _ANN.search(text)
        if m and text.strip().startswith(("#", "//", "/*", "*")):
            for rid in re.split(r"\s*,\s*", m.group(3)):
                pending.append((m.group(1), m.group(2), rid))
            continue
        if pending and text.strip():
            for kind, eng, rid in pending:
                out.append(Expectation(line=i, rule=rid, kind=kind, engine=eng))
            pending = []
    return out


def _matches(check_id: str, rule_id: str) -> bool:
    return check_id == rule_id or check_id.endswith("." + rule_id)


def expectations_for(exps: list[Expectation], engine_name: str) -> dict:
    """(line, rule) -> kind for one engine, engine-specific annotations winning."""
    out: dict[tuple[int, str], str] = {}
    for e in exps:
        if e.engine is None:
            out.setdefault((e.line, e.rule), e.kind)
    for e in exps:
        if e.engine == engine_name:
            out[(e.line, e.rule)] = e.kind
    return out


def check_file(records: dict, path: str, rule_id: str, engine_name: str) -> dict:
    exps = [e for e in parse_annotations(path) if e.rule == rule_id]
    want = expectations_for(exps, engine_name)
    rec = records.get(os.path.abspath(path))
    result = {"file": path, "engine": engine_name, "status": "pass", "problems": [],
              "counts": {"ruleid": 0, "ok": 0, "todoruleid": 0, "todook": 0}}
    if rec is None or rec["status"] not in (E.OK,):
        result["status"] = "error"
        result["problems"].append(f"scan {rec['status'] if rec else 'missing'}: " + "; ".join(
            d["message"][:200] for d in (rec or {}).get("diagnostics", [])))
        return result
    for cd in rec.get("config_diagnostics") or []:
        if cd["kind"] in ("rules-unloadable", "rules-skipped"):
            result["status"] = "error"
            result["problems"].append(f"{cd['kind']}: {cd.get('rule_ids')}")
    hits = {int(f["start"]["line"]) for f in rec["findings"] if _matches(f["check_id"], rule_id)}
    for (line, rid), kind in sorted(want.items()):
        result["counts"][kind] += 1
        present = line in hits
        if kind == "ruleid" and not present:
            result["problems"].append(f"line {line}: expected a finding (ruleid), none")
        elif kind == "ok" and present:
            result["problems"].append(f"line {line}: unexpected finding (ok)")
        elif kind == "todoruleid" and present:
            result["problems"].append(f"line {line}: stale-limitation: todoruleid now reported")
        elif kind == "todook" and not present:
            result["problems"].append(f"line {line}: stale-limitation: todook no longer reported")
    annotated = {line for (line, _r), k in want.items() if k in ("ruleid", "todook")}
    for line in sorted(hits - annotated):
        result["problems"].append(f"line {line}: finding on an unannotated line")
    if result["problems"] and result["status"] == "pass":
        result["status"] = "fail"
    return result


def run(rule_path: str, files: list[str], engine: E.EngineIdentity,
        options: E.ScanOptions, cache: E.ScanCache | None = None) -> list[dict]:
    cfg = E.ConfigSet.from_paths([rule_path])
    with open(rule_path, encoding="utf-8") as f:
        import yaml
        rule_id = (yaml.safe_load(f)["rules"][0])["id"]
    recs = E.scan(engine, cfg, files, options, cache)
    return [check_file(recs, p, rule_id, engine.name) for p in files]
