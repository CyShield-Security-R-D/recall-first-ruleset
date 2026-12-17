# Using vygl-rules: the catalog, the reviewed pack, and the three usage modes

## Install

The catalog needs nothing but an engine. The tooling is a small Python package; no
model provider is needed or contacted unless you name one.

```bash
git clone <this repository> vygl-rules && cd vygl-rules
python3 -m pip install -e .            # pyyaml + jsonschema; console script `vygl-rules`
# an engine: opengrep (production mode) and/or semgrep (reference engine)
opengrep --version                      # tested: 1.25.0
semgrep --version                       # tested: 1.177.0 and 1.165.0 (the CI pin)
```

Optional extras:

| Need | Install |
|---|---|
| Run the repository's tests | `python3 -m pip install -e '.[dev]'` (pytest) |
| Python repair examples | `flask`, `fastapi`, `httpx` (their tests import them) |
| JavaScript/TypeScript repair examples | Node.js ≥ 22.18 (built-in test runner, type stripping, `node:sqlite`); no npm install |
| Real model inference with Anthropic models | `python3 -m pip install -e '.[anthropic]'` and credentials the SDK can resolve |

Everything else — discovery, scanning, inspection, evidence collection, deterministic
assessment, recorded-response replay, repair validation, SARIF export — works offline.

The package ships code and contracts only. Rules, knowledge and packs are data in the
checkout. The CLI finds the checkout by looking, in order, at `--root`, then
`$VYGL_RULES_ROOT`, then the nearest ancestor of the current directory that holds `rules/`
and `knowledge/`, and finally the checkout it was installed from with `-e`. It assumes no
home-directory layout.

## Existing users: scanning without the new interfaces

Nothing changed for engine-only use; rule ids are stable:

```bash
opengrep scan --taint-intrafile --config rules/ path/to/code        # the full catalog
opengrep scan --taint-intrafile --config rules/python/flask/sql-injection.yaml path/to/code
```

The reviewed pack is an explicit selection (`packs/reviewed/pack.yaml`); its rules are
ordinary catalog rules carrying one extra metadata key, `vygl_spec`, that points at their
specification. See [pack/README.md](pack/README.md) for what "reviewed" means and what it
does not.

## Mode 1 — scanner with AI assistance

A scan produces evidence-bearing findings and an investigation report: what the match
observed, which security conditions are established, contradicted or unresolved, and what
information is missing.

```bash
vygl-rules investigate examples/apps/flask-shop --pack reviewed -o out/flask-shop
# out/flask-shop/{scan.json, evidence.json, assessments.json, results.sarif, report.md}
```

Without `--provider`, assessment is deterministic: conditions the rule match establishes
plus the specification's context checks. It never concludes "safe". To see the verifier
protocol end to end offline, use the hand-written (not model) responses that ship with
the demo apps:

```bash
vygl-rules investigate examples/apps/flask-shop --pack reviewed \
    --provider authored --responses examples/apps/flask-shop/authored-responses.yaml \
    -o out/flask-shop-authored
```

Two of those responses are deliberately wrong (one trusts a misleading comment, one credits
quote-doubling); the report shows them downgraded to `unresolved` and why.

The steps separately, with machine-readable I/O:

```bash
vygl-rules scan TARGET --pack reviewed -o scan.json --sarif scan.sarif [--strict]
vygl-rules evidence scan.json -o evidence.json [--strategy rule-directed|generic|fixed-local]
vygl-rules assess scan.json --evidence evidence.json -o assessments.json [--provider ...]
vygl-rules export scan.json --assessments assessments.json --sarif out.sarif --bundle bundle.json
```

`scan` exits 2 under `--strict` when any file was not completely scanned (engine failure,
timeout, partial parse, unloadable rule); without `--strict` the problems are listed in
`scan_problems` and on stderr.

## Mode 2 — rules used by an AI agent

An agent discovers applicable rules, reads what they mean, runs them, investigates a match,
and validates a candidate repair — through the same interfaces:

```bash
vygl-rules discover examples/apps/flask-shop --pack reviewed      # which rules apply, and why
vygl-rules inspect vygl.python.flask.sql-injection                 # spec + class knowledge
vygl-rules scan examples/apps/flask-shop --rules vygl.python.flask.sql-injection -o scan.json
vygl-rules evidence scan.json --finding <finding id> -o evidence.json
vygl-rules validate-repair vygl.python.flask.sql-injection \
    --candidate examples/repairs/python-flask-sql-injection/repaired.py        # valid
vygl-rules validate-repair vygl.python.flask.sql-injection \
    --candidate examples/repairs/python-flask-sql-injection/candidates/evasive.py   # insecure
```

`validate-repair` runs the example's security tests (which must fail on the vulnerable
version) and behaviour tests (which must pass on it) against the candidate, in a temporary
directory with a scrubbed environment, and records whether the rule still reports it. The
verdict comes from the tests only: the evasive candidate clears the alert and is
`insecure`; three of the six reference repairs are `valid` although the rule still reports
them. It executes only the example's tests, never code from a scanned repository.

For agents that speak MCP, the same operations are available over stdio:

```bash
vygl-rules serve --workspace /path/to/repository
# tools: discover_rules, inspect_rule, scan, get_finding, collect_evidence,
#        assess_claim, validate_repair, export_sarif
```

`assess_claim` lets the agent submit its own judgement in the `structured.v1` format; the
server applies the same normalisation as for any model (unsupported claims become
`unresolved`). Paths outside `--workspace` are refused.

## Mode 3 — AI verifier

A provider returns vulnerable, not_vulnerable, not_applicable or unresolved, linked to
evidence ids and code quotes. Normalisation rules (N1–N5 in `vygl_rules/assess.py`):
evidence ids must exist; a contradiction or an effective mitigation needs a quoted line of
code (comments do not count); invalid, insufficient and unlisted mitigations are never
credited; neutralisation conditions can only be contradicted through a credited
mitigation; provider errors, refusals, truncation and malformed output are `status:
error` with no verdict.

Real inference is an explicit step:

```bash
# Anthropic (official SDK; structured outputs; refusal fallbacks off unless --fallbacks)
vygl-rules assess scan.json --evidence evidence.json --provider anthropic \
    --model claude-opus-5 --record out/recording.jsonl --max-calls 50 -o assessments.json

# any chat-completions endpoint (e.g. a local model server) for a second model family
vygl-rules assess scan.json --evidence evidence.json --provider openai-compatible \
    --base-url http://127.0.0.1:8000/v1 --model <model> --record out/recording.jsonl

# replay a recording offline: same request digest -> same response, otherwise an error
vygl-rules assess scan.json --evidence evidence.json --provider replay \
    --responses out/recording.jsonl -o assessments.json
```

A remote provider prints what it will receive to stderr before any call. `--max-calls`
bounds spend; exceeding it is an operational error. Assessment identity covers the
finding, specification and class-knowledge digests, the evidence bundle, provider, model,
prompt template digest and adapter version; `--assess-cache DIR` reuses an assessment only
on an identical identity and never caches errors. No live provider run has been performed
for this release (see [IMPLEMENTATION-RECORD.md](IMPLEMENTATION-RECORD.md)).

## Maintaining the pack

```bash
vygl-rules knowledge check          # schemas + dangling references
vygl-rules pack test                # semantic tests on each declared engine mode + repair examples
vygl-rules pack test --rule RULE_ID # one rule, while iterating (never writes the validation record)
vygl-rules pack lock                # regenerate pack identity (packs/reviewed/pack.lock.json)
vygl-rules pack check               # everything a 'reviewed' label requires
vygl-rules docs                     # regenerate docs/pack and docs/knowledge
python3 benchmark/rule_parity.py --before OLD_RULES_DIR --after-dir NEW_RULES_DIR --cve --out docs/evidence/x.json
```

Contracts: `vygl_rules/contracts/*.v1.schema.json` (class knowledge, spec, pack, finding,
evidence, assessment, repair validation; evaluation cases and configurations, which are
not part of pack identity).

## Evaluating investigation

`benchmark/eval_investigation.py` runs frozen configurations (arms A–E) over frozen case
sets and writes a replayable run with a report. `make eval-demo` shows the plumbing with
hand-written responses. The protocol is [eval/PROTOCOL.md](eval/PROTOCOL.md); cases,
configurations, the live-run command and its estimate are in
[../benchmark/eval/README.md](../benchmark/eval/README.md). See [CONTRIBUTING.md](../CONTRIBUTING.md) for adding
a rule or correcting knowledge with a regression.

## Limits you should know

- Analysis is intra-file taint. Flows across files are invisible to every rule; evidence
  collection navigates textually and reports what it could not resolve.
- The reviewed rules are framework-handler rules. On the development CVE corpus they
  report the annotated defect in 2 of 43 cases in their cells, where the whole catalog
  (mostly the LOW-confidence `-audit` companions) reports 19; see [pack/README.md](pack/README.md).
- "Reviewed" reflects author self-review by an AI agent plus executable checks; no rule
  has independent human review yet.
