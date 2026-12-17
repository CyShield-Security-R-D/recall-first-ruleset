#!/usr/bin/env python3
"""Investigation evaluation (M4): run, score, estimate, and materialise case trees.

    python3 benchmark/eval_investigation.py run --config benchmark/eval/configs/X.yaml \
        --out benchmark/eval/runs/<date>-X [--trees DIR] [--scan-cache DIR] \
        [--record FILE] [--allow-remote]
    python3 benchmark/eval_investigation.py score RUN_DIR
    python3 benchmark/eval_investigation.py estimate --config ... [--model M]
    python3 benchmark/eval_investigation.py materialize --cases FILE --trees DIR

Protocol: docs/eval/PROTOCOL.md. A remote provider is used only with --allow-remote,
after the request count, the model and the estimated cost are printed. Every call goes
through a call budget (config budget.max_calls) and, with --record, into a replayable
recording.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)

from vygl_rules.eval import investigation as I  # noqa: E402
from vygl_rules.providers import (BudgetedProvider, ProviderError,  # noqa: E402
                                  RecordingProvider, make_provider)


def build_provider(cfg: dict, record: str | None, allow_remote: bool):
    pc = cfg["provider"]
    if pc["kind"] == "none":
        return None
    opts = {k: v for k, v in (("base_url", pc.get("base_url")), ("effort", pc.get("effort")),
                              ("responses", pc.get("responses")),
                              ("timeout", cfg["budget"]["timeout_s"])) if v is not None}
    if opts.get("responses"):
        rs = opts["responses"]
        rs = [os.path.join(REPO, r) for r in ([rs] if isinstance(rs, str) else rs)]
        opts["responses"] = rs[0] if len(rs) == 1 else rs
    p = make_provider(pc["kind"], pc.get("model"), **opts)
    if p.remote and not allow_remote:
        raise ProviderError("configuration", f"{pc['kind']} is a remote provider: pass "
                            "--allow-remote to send repository content to it")
    if record:
        p = RecordingProvider(p, record)
    if cfg["budget"]["max_calls"]:
        p = BudgetedProvider(p, cfg["budget"]["max_calls"])
    return p


def cmd_run(a) -> int:
    cfg = I.load_config(a.config)
    try:
        prov = build_provider(cfg, a.record, a.allow_remote)
    except ProviderError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if prov is not None and prov.remote:
        est = I.estimate(a.config, REPO, a.trees, a.scan_cache)
        print(f"remote provider {prov.identity()}: {est['model_calls']} calls, input "
              f"~{est['input_tokens_range']} tokens, estimated USD {est['cost_usd_range']}. "
              "Repository content quoted as evidence will be sent to it.", file=sys.stderr)
    rec = I.run(a.config, REPO, a.out, prov, a.trees, a.scan_cache, a.only,
                log=lambda m: print(m, file=sys.stderr))
    s = I.score(a.out)
    print(f"run -> {a.out} ({rec['model_calls']} model calls; operational failures "
          f"{rec['operational_failures'] or 'none'})")
    for arm, x in s["arms"].items():
        print(f"  {arm}: completed {x['completion']['completed']}/{x['cases']}, "
              f"wrong dismissals {x['wrong_dismissals']['count']}, unsupported vulnerable "
              f"{x['unsupported_vulnerable']['count']}, correct "
              f"{x['primary']['correct']}/{x['primary']['adjudicated']}")
    return 0


def cmd_score(a) -> int:
    s = I.score(a.run_dir)
    print(f"summary -> {os.path.join(a.run_dir, 'summary.json')}, report.md")
    for c in s["comparisons"]:
        print(f"  {c['question']} {c['a']} vs {c['b']}: {c['decision']}")
    return 0


def cmd_estimate(a) -> int:
    est = I.estimate(a.config, REPO, a.trees, a.scan_cache, a.model)
    text = json.dumps(est, indent=1)
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)
    return 0


def cmd_materialize(a) -> int:
    cases = I.load_cases(a.cases)["cases"]
    seen, bad = set(), 0
    os.makedirs(a.trees, exist_ok=True)
    for c in cases:
        key = (c["source"].get("repo"), c["source"].get("commit"))
        if key in seen or not all(key):
            continue
        seen.add(key)
        ok, detail = I.materialize(c, a.trees)
        bad += 0 if ok else 1
        print(f"{I.tree_name(*key)}  {'ok' if ok else 'FAILED'}  {detail}")
    print(f"{len(seen) - bad}/{len(seen)} trees in {a.trees}")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--config", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--trees", help="directory of materialised full trees")
    r.add_argument("--scan-cache", help="content-addressed scan cache directory")
    r.add_argument("--record", help="append every model exchange to this JSONL recording")
    r.add_argument("--allow-remote", action="store_true")
    r.add_argument("--only", action="append", help="restrict to case id(s) (debugging)")
    r.set_defaults(fn=cmd_run)
    s = sub.add_parser("score")
    s.add_argument("run_dir")
    s.set_defaults(fn=cmd_score)
    e = sub.add_parser("estimate")
    e.add_argument("--config", required=True)
    e.add_argument("--trees")
    e.add_argument("--scan-cache")
    e.add_argument("--model")
    e.add_argument("--out")
    e.set_defaults(fn=cmd_estimate)
    m = sub.add_parser("materialize")
    m.add_argument("--cases", required=True)
    m.add_argument("--trees", required=True)
    m.set_defaults(fn=cmd_materialize)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
