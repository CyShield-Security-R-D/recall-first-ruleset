"""vygl-rules command line. Every command has JSON I/O; see docs/USAGE.md.

    vygl-rules discover TARGET --pack reviewed
    vygl-rules inspect vygl.python.flask.sql-injection
    vygl-rules scan TARGET --pack reviewed -o scan.json [--sarif out.sarif]
    vygl-rules evidence scan.json -o evidence.json
    vygl-rules assess scan.json --evidence evidence.json [--provider replay --responses r.jsonl]
    vygl-rules investigate TARGET --pack reviewed -o out/   (all of the above + report)
    vygl-rules validate-repair RULE_ID --candidate FILE
    vygl-rules export scan.json --assessments assessments.json --sarif out.sarif
    vygl-rules pack lock|check|test [--pack reviewed]
    vygl-rules knowledge check
    vygl-rules docs [--check]

No command sends anything to a remote service unless --provider names a remote
provider explicitly.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import sys

from . import __version__, contracts
from . import engine as E
from .knowledge import KnowledgeBase
from .paths import RootNotFound, find_root
from .providers import ProviderError


def _dump(obj, path: str | None) -> None:
    text = json.dumps(obj, indent=1, sort_keys=False) + "\n"
    if path and path != "-":
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


def _load(path: str):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _err(msg: str, code: int = 1) -> int:
    print(f"vygl-rules: {msg}", file=sys.stderr)
    return code


def _selection(args, root, kb):
    from .runner import select
    rules = [r.strip() for r in (args.rules or "").split(",") if r.strip()] or None
    return select(root, kb, args.pack, rules)


def _provider(args):
    from .providers import BudgetedProvider, RecordingProvider, make_provider
    opts = {}
    if getattr(args, "responses", None):
        opts["responses"] = args.responses
    if getattr(args, "base_url", None):
        opts["base_url"] = args.base_url
    if getattr(args, "effort", None):
        opts["effort"] = args.effort
    if getattr(args, "fallbacks", False):
        opts["fallbacks"] = True
    p = make_provider(args.provider, args.model, **opts)
    if p is None:
        return None
    if p.remote:
        print(f"vygl-rules: sending finding evidence to remote provider "
              f"{p.identity()}", file=sys.stderr)
    if args.record:
        p = RecordingProvider(p, args.record)
    if args.max_calls:
        p = BudgetedProvider(p, args.max_calls)
    return p


def _add_select(p):
    p.add_argument("--pack", default=None, help="pack id under packs/ (e.g. reviewed)")
    p.add_argument("--rules", default=None, help="comma-separated rule ids")


def _add_provider(p):
    p.add_argument("--provider", default="none",
                   help="none (default) | authored | replay | anthropic | openai-compatible")
    p.add_argument("--model", default=None)
    p.add_argument("--responses", default=None, help="recorded (replay) or hand-written (authored) responses")
    p.add_argument("--record", default=None, help="append every model exchange here")
    p.add_argument("--base-url", default=None, help="openai-compatible endpoint")
    p.add_argument("--effort", default=None, help="anthropic effort (default high)")
    p.add_argument("--fallbacks", action="store_true",
                   help="anthropic: allow refusal fallbacks to another model (recorded)")
    p.add_argument("--prompt", default="structured.v1",
                   help="structured.v1 (default) | conventional.v1")
    p.add_argument("--max-calls", type=int, default=0, help="model call budget (0 = none)")
    p.add_argument("--assess-cache", default=None, help="assessment cache directory")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="vygl-rules", description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=None, help="vygl-rules checkout (default: auto)")
    ap.add_argument("--version", action="version", version=f"vygl-rules {__version__}")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("discover", help="which rules apply to a repository, and why")
    p.add_argument("target")
    _add_select(p)

    p = sub.add_parser("inspect", help="a rule's specification, knowledge and identity")
    p.add_argument("rule_id")

    p = sub.add_parser("scan", help="run selected rules; normalised findings as JSON")
    p.add_argument("target")
    _add_select(p)
    p.add_argument("--engine", default="opengrep")
    p.add_argument("--cache", default=None, help="scan cache directory")
    p.add_argument("-o", "--out", default=None)
    p.add_argument("--sarif", default=None)
    p.add_argument("--strict", action="store_true", help="exit 2 if any scan is incomplete")

    p = sub.add_parser("evidence", help="bounded context for findings")
    p.add_argument("scan")
    p.add_argument("--finding", action="append", default=None)
    p.add_argument("--strategy", default="rule-directed",
                   choices=["rule-directed", "generic", "fixed-local"])
    p.add_argument("-o", "--out", default=None)

    p = sub.add_parser("assess", help="evidence-linked assessments")
    p.add_argument("scan")
    p.add_argument("--evidence", required=True)
    _add_provider(p)
    p.add_argument("-o", "--out", default=None)

    p = sub.add_parser("investigate", help="scan + evidence + assess + report")
    p.add_argument("target")
    _add_select(p)
    p.add_argument("--engine", default="opengrep")
    p.add_argument("--strategy", default="rule-directed",
                   choices=["rule-directed", "generic", "fixed-local"])
    _add_provider(p)
    p.add_argument("-o", "--out", required=True, help="output directory")

    p = sub.add_parser("validate-repair", help="check a candidate repair on a supplied example")
    p.add_argument("rule_id")
    p.add_argument("--candidate", required=True)
    p.add_argument("--example", default=None)
    p.add_argument("--engine", default=None)
    p.add_argument("-o", "--out", default=None)

    p = sub.add_parser("export", help="SARIF and a provenance bundle")
    p.add_argument("scan")
    p.add_argument("--assessments", default=None)
    p.add_argument("--evidence", default=None)
    p.add_argument("--sarif", default=None)
    p.add_argument("--bundle", default=None)

    p = sub.add_parser("pack", help="pack identity, checks and semantic tests")
    p.add_argument("action", choices=["lock", "check", "test", "show"])
    p.add_argument("--pack", default="reviewed")
    p.add_argument("--check", action="store_true", help="lock: fail if stale")
    p.add_argument("--no-validation", action="store_true",
                   help="check: skip the validation-record requirement")
    p.add_argument("--no-write", action="store_true",
                   help="test: re-execute without replacing the committed validation record")
    p.add_argument("--rule", action="append", default=None,
                   help="test: only this rule id (repeatable; implies --no-write)")

    p = sub.add_parser("knowledge", help="validate knowledge records")
    p.add_argument("action", choices=["check"])

    p = sub.add_parser("docs", help="generate rule documentation from the knowledge")
    p.add_argument("--check", action="store_true")
    p.add_argument("--pack", default="reviewed")

    p = sub.add_parser("serve", help="agent protocol (MCP over stdio) wrapping these commands")
    p.add_argument("--pack", default="reviewed")
    p.add_argument("--workspace", default=None,
                   help="directory all targets must lie in (default: current directory)")

    args = ap.parse_args(argv)
    try:
        root = find_root(args.root)
    except RootNotFound as e:
        return _err(str(e))
    kb = KnowledgeBase.load(root)
    try:
        return COMMANDS[args.cmd](args, root, kb)
    except (ValueError, FileNotFoundError, contracts.ContractError) as e:
        return _err(str(e))
    except ProviderError as e:
        return _err(f"provider {e.kind}: {e}")


# ------------------------------------------------------------------- commands

def cmd_discover(args, root, kb):
    from .runner import discover_rules
    sel = _selection(args, root, kb)
    _dump(discover_rules(root, args.target, kb, sel), None)
    return 0


def cmd_inspect(args, root, kb):
    from .runner import inspect_rule
    _dump(inspect_rule(root, kb, args.rule_id), None)
    return 0


def cmd_scan(args, root, kb):
    from .report import sarif
    from .runner import scan
    sel = _selection(args, root, kb)
    res = scan(root, args.target, kb, sel, args.engine, args.cache)
    _dump(res, args.out)
    if args.sarif:
        _dump(sarif(res), args.sarif)
    if res["scan_problems"]:
        for pr in res["scan_problems"]:
            print(f"vygl-rules: incomplete scan: {pr}", file=sys.stderr)
        if args.strict:
            return 2
    return 0


def cmd_evidence(args, root, kb):
    from .runner import evidence_for
    _dump(evidence_for(_load(args.scan), kb, args.strategy, args.finding), args.out)
    return 0


def cmd_assess(args, root, kb):
    from .runner import assess_all
    res = assess_all(_load(args.scan), _load(args.evidence), kb, _provider(args), args.prompt,
                     args.assess_cache)
    _dump(res, args.out)
    return 0


def cmd_investigate(args, root, kb):
    from .report import investigation_markdown, sarif
    from .runner import assess_all, evidence_for, scan
    sel = _selection(args, root, kb)
    out = args.out
    res = scan(root, args.target, kb, sel, args.engine)
    bundles = evidence_for(res, kb, args.strategy)
    assessments = assess_all(res, bundles, kb, _provider(args), args.prompt, args.assess_cache)
    _dump(res, os.path.join(out, "scan.json"))
    _dump(bundles, os.path.join(out, "evidence.json"))
    _dump(assessments, os.path.join(out, "assessments.json"))
    _dump(sarif(res, assessments), os.path.join(out, "results.sarif"))
    with open(os.path.join(out, "report.md"), "w", encoding="utf-8") as f:
        f.write(investigation_markdown(res, bundles, assessments))
    counts: dict[str, int] = {}
    for a in assessments.values():
        k = a["verdict"] if a["status"] == "completed" else "error"
        counts[k] = counts.get(k, 0) + 1
    print(f"{len(res['findings'])} finding(s); assessments: {counts}; "
          f"report: {os.path.join(out, 'report.md')}", file=sys.stderr)
    for pr in res["scan_problems"]:
        print(f"vygl-rules: incomplete scan: {pr}", file=sys.stderr)
    return 0


def cmd_validate_repair(args, root, kb):
    from .repair import run_example
    spec = kb.spec_for_rule(args.rule_id)
    if spec is None:
        return _err(f"no specification for {args.rule_id}")
    exs = spec.doc["repair"]["examples"]
    ex = next((e for e in exs if args.example in (None, e["id"])), None)
    if ex is None:
        return _err(f"no repair example {args.example!r} for {args.rule_id}")
    rec = run_example(root, spec.doc, ex, args.candidate, args.engine)
    contracts.validate(rec, "vygl.repair-validation/1")
    _dump(rec, args.out)
    return 0 if rec["verdict"] == "valid" else 3


def cmd_export(args, root, kb):
    from .report import sarif
    res = _load(args.scan)
    assessments = _load(args.assessments) if args.assessments else {}
    if args.sarif:
        _dump(sarif(res, assessments), args.sarif)
    if args.bundle:
        bundle = {"schema": "vygl.provenance-bundle/1", "tool": {"name": "vygl-rules",
                                                                 "version": __version__},
                  "created": _dt.datetime.now(_dt.timezone.utc).replace(
                      microsecond=0).isoformat(),
                  "scan": res, "evidence": _load(args.evidence) if args.evidence else None,
                  "assessments": assessments,
                  "contracts": {n: os.path.basename(f) for n, f in contracts.SCHEMAS.items()}}
        _dump(bundle, args.bundle)
    return 0


def cmd_pack(args, root, kb):
    from .packs import Pack
    pack = Pack.load(root, args.pack, kb)
    if args.action == "show":
        _dump({"identity": pack.identity(), "rules": pack.entries()}, None)
        return 0
    if args.action == "lock":
        text = pack.render_lock()
        if args.check:
            try:
                cur = open(pack.lock_path(), encoding="utf-8").read()
            except OSError:
                cur = None
            if cur != text:
                return _err("pack.lock.json is stale; run `vygl-rules pack lock`")
            return 0
        with open(pack.lock_path(), "w", encoding="utf-8") as f:
            f.write(text)
        print(f"wrote {os.path.relpath(pack.lock_path(), root)}: {pack.identity()['ref']}",
              file=sys.stderr)
        return 0
    if args.action == "check":
        issues = pack.check(require_validation=not args.no_validation)
        for i in issues:
            print(str(i), file=sys.stderr)
        errors = [i for i in issues if i.level == "error"]
        print(f"pack {pack.identity()['ref']}: {len(errors)} error(s), "
              f"{len(issues) - len(errors)} warning(s)", file=sys.stderr)
        return 1 if errors else 0
    if args.action == "test":
        from .packtest import run_pack_tests
        if args.rule:
            args.no_write = True
        v = run_pack_tests(root, pack, only=args.rule)
        if not args.no_write:
            with open(pack.validation_path(), "w", encoding="utf-8") as f:
                json.dump(v, f, indent=1, sort_keys=True)
                f.write("\n")
        bad = [(rid, r) for rid, r in v["rules"].items() if not r["ok"]]
        for rid, r in bad:
            print(f"FAIL {rid}: {r['problems']}", file=sys.stderr)
        print(f"pack test: {len(v['rules']) - len(bad)}/{len(v['rules'])} rules pass; "
              + ("record not written (--no-write)" if args.no_write else
                 f"record -> {os.path.relpath(pack.validation_path(), root)}"), file=sys.stderr)
        return 1 if bad else 0
    return 1


def cmd_knowledge(args, root, kb):
    issues = kb.validate()
    for i in issues:
        print(str(i), file=sys.stderr)
    errors = [i for i in issues if i.level == "error"]
    print(f"knowledge: {len(kb.classes)} class record(s), {len(kb.specs)} spec(s), "
          f"{len(errors)} error(s)", file=sys.stderr)
    return 1 if errors else 0


def cmd_docs(args, root, kb):
    from .docgen import generate
    changed = generate(root, kb, args.pack, check=args.check)
    if args.check and changed:
        return _err("generated docs are stale; run `vygl-rules docs`: " + ", ".join(changed))
    return 0


def cmd_serve(args, root, kb):
    from .mcp import serve
    return serve(root, kb, args.pack, args.workspace)


COMMANDS = {"discover": cmd_discover, "inspect": cmd_inspect, "scan": cmd_scan,
            "evidence": cmd_evidence, "assess": cmd_assess, "investigate": cmd_investigate,
            "validate-repair": cmd_validate_repair, "export": cmd_export, "pack": cmd_pack,
            "knowledge": cmd_knowledge, "docs": cmd_docs, "serve": cmd_serve}

if __name__ == "__main__":
    raise SystemExit(main())
