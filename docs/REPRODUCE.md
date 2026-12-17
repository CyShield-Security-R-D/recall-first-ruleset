# Reproducing this release candidate from a clean checkout

Every command below runs from the repository root. Steps 1–5 need no network after
installation, no model provider and no credentials. Steps 6–7 fetch public git
repositories. Step 8 is the only one that would call a paid model, and it has not been
run.

## External prerequisites

| Needed for | Requirement | Tested with |
|---|---|---|
| everything | Python ≥ 3.10, git | CPython 3.12 |
| scanning (production mode) | `opengrep` on PATH | 1.25.0 |
| reference engine, `make test` | `semgrep` on PATH | 1.177.0 locally; CI pins 1.165.0; the pack's semantic tests pass on both |
| JS/TS repair examples | Node.js ≥ 22.18 | 22.x |
| Python repair examples | `flask`, `fastapi`, `httpx` | |
| real-CVE benchmark (step 6) | network access to GitHub/GitLab, about 1 GB of disk | |
| live model evaluation (step 8) | provider credentials and an authorised budget | not run |

## 1. Install

```bash
git clone <repository> vygl-rules && cd vygl-rules
python3 -m pip install -e '.[dev]'           # pyyaml, jsonschema, pytest; console script vygl-rules
python3 -m pip install flask fastapi httpx   # only for the Python repair examples
vygl-rules --version
```

## 2. Checks (what CI runs)

```bash
make check      # lint, NOTICE, manifest, knowledge, pack lock + validation, docs, pytest, semgrep --test
make parity     # opengrep must load every rule except the 29 recorded in ingest/known-unloadable-opengrep.txt
```

Expected: lint 0 errors. The pack identity matches `packs/reviewed/pack.lock.json`.
`semgrep --test` passes 2,070/2,070 on semgrep 1.165.0 (the CI pin). On 1.177.0 one
Solidity rule fails (see `docs/IMPLEMENTATION-RECORD.md`). `make parity` reports 29 known unloadable rules and
0 new.

## 3. The reviewed pack

```bash
vygl-rules pack show | head -40                 # identity and per-rule status
vygl-rules pack test --no-write                 # semantic tests on opengrep and semgrep + repair examples
vygl-rules pack check                           # what the "reviewed" label requires
```

Expected: `pack test: 30/30 rules pass`. About 15 minutes on a laptop.

## 4. The three usage modes, offline

```bash
vygl-rules investigate examples/apps/flask-shop --pack reviewed -o out/flask-shop
vygl-rules investigate examples/apps/flask-shop --pack reviewed \
    --provider authored --responses examples/apps/flask-shop/authored-responses.yaml -o out/flask-authored
vygl-rules validate-repair vygl.python.flask.sql-injection \
    --candidate examples/repairs/python-flask-sql-injection/candidates/evasive.py     # verdict: insecure
vygl-rules serve --workspace examples/apps/flask-shop    # MCP over stdio; Ctrl-D to stop
```

The expected verdicts per finding are in `examples/apps/*/expected.yaml`; the tests in
`tests/test_pipeline.py` check them. The authored responses are hand-written, not model
output.

## 5. Evaluation plumbing and the deterministic arm

```bash
make eval-demo                                   # out/eval-demo/report.md; no decision is printed
python3 benchmark/eval/build_dev_cases.py        # rebuilds benchmark/eval/cases/dev.yaml identically
```

## 6. Real-CVE detection benchmark (network)

```bash
python3 benchmark/fetch_cve.py                    # sparse checkouts into vendor/cve/ (git-ignored)
python3 benchmark/fetch_cve.py --record           # acquisition records (git blob ids)
python3 benchmark/score_cve.py --compare --run-dir benchmark/runs/<date>-rerun
python3 benchmark/compare_v1_v2.py benchmark/runs/<date>-rerun      # per-case v1 -> v2 changes
```

Compare the result with `benchmark/runs/2026-09-23-baseline-v2/summary.json`. Partial-scan
counts can differ by a few between runs, because rule timeouts depend on machine load.
Every case records its scan state, and timeouts are never cached. `--compare` also scores
semgrep-rules as an oracle. That needs a checkout at `vendor/semgrep-rules`: run
`git clone https://github.com/semgrep/semgrep-rules vendor/semgrep-rules` (the directory
is git-ignored). The baseline used commit `b26496d72915`. Its licence restricts use: it
is run locally here and never redistributed.

Deterministic arm on the development investigation cases (uses the trees from step 6):

```bash
python3 benchmark/eval_investigation.py run --config benchmark/eval/configs/dev-deterministic.yaml \
    --out out/dev-deterministic
diff <(jq -S .arms out/dev-deterministic/summary.json) \
     <(jq -S .arms benchmark/eval/runs/2026-09-23-dev-deterministic/summary.json)
```

## 7. Rule parity for a change you make

```bash
cp -r rules/<the rules you will change> /tmp/before/
# ... edit ...
python3 benchmark/rule_parity.py --before /tmp/before --after rules/<changed>.yaml --cve --out /tmp/parity.json
```

## 8. Live model evaluation (not run; needs the owner's authorisation)

The exact commands, the frozen configuration and the resource estimate (1,032 calls,
about $52 typical and $430 upper bound at recorded list prices) are in
[benchmark/eval/README.md](../benchmark/eval/README.md). Nothing in steps 1–7 depends on it.

## What reproducing these steps does not establish

Passing fixtures and semantic tests show behaviour on examples, not soundness. Rules
loading in the engine is not detection parity. Hand-written or scripted provider
responses measure plumbing, not a model. A repair that removes an alert is not thereby
correct. Development-corpus numbers are not held-out results.
