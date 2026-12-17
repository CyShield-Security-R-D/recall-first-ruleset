# Implementation record — ROADMAP.md

Compact, durable record of what was built for [ROADMAP.md](../ROADMAP.md), why, how it
was checked, and what remains. Updated as work lands; large transcripts are not kept.
Status vocabulary (per the roadmap): *not started · in progress · implemented ·
validated · awaiting external evidence*. "Validated" means the stated checks ran.

## Milestone status

| Stage | Status | Evidence |
|---|---|---|
| M0 reliable measurements | validated | §M0 |
| M1 contracts + six worked examples | validated | §M1 |
| M2 reviewed pilot pack | validated: 30 of 30 target rules reviewed (author self-review), 231 candidates with dispositions. Independent human review is **awaiting external evidence** | §M2 |
| M3 portable integration | validated offline (three modes, deterministic and authored). A live provider run is **awaiting credentials and authorisation** | §M3 |
| M4 evaluation | implemented and validated offline (protocol, contracts, runner, scoring, report, 86 development cases, deterministic run, estimate). The live run is **awaiting the owner's budget decision**; held-out cases are **awaiting collection and human adjudication** | §M4 |
| M5 release candidate | implemented (packaging, docs, migration, reproduction guide, provenance inventory, contribution example and templates, README). The licence is **awaiting the owner's decision**; publication and independent reproduction are separate outcomes | §M5 |

## Starting state (inspected 2026-09-22)

- HEAD `b809f9c`; local changes: README roadmap link (modified), ROADMAP.md (new). Both
  preserved.
- `manifest.json` `0.4.0+5c2567d9de93`, 2,070 rule files. README/STATS still say 1,833
  rules (stale since 2026-07-04; see the evidence ledger).
- Engines on this machine: opengrep 1.25.0 (CI pin v1.25.0), semgrep 1.177.0 (CI pins
  1.165.0). Python 3.12, Node 22.23. No model-provider credentials in the environment.
- The legacy scorer reproduced 121/319 flagged and 67/319 per-rule caught (vygl on
  opengrep) and 73/319, 40/319 (semgrep-rules on semgrep) from the existing cache,
  exactly as the roadmap snapshot states.

## Decisions

| # | Decision | Rationale |
|---|---|---|
| D1 | New importable package `vygl_rules/` (+ `pyproject.toml`, console script `vygl-rules`); deps pyyaml + jsonschema only; `anthropic` SDK is an optional extra | M3 needs a library + CLI; scanning and scoring share the engine layer; small dependency set keeps it portable |
| D2 | `benchmark/score_cve_v1.py` is a frozen copy of the historical scorer; `benchmark/score_cve.py` is v2 on top of `vygl_rules/eval/cve.py` | Preserves historical reproduction while the default path is corrected; v1 keeps its own cache dir |
| D3 | Five explicit scan states (ok, partial, failed, unsupported, missing); only `ok` is a complete negative; only deterministic states are cached | Demonstrated: config errors, missing targets and rule timeouts all produce `results: []` that v1 cached as clean |
| D4 | Scan cache key = sha256 over scanner version, engine (name, version, executable digest), result-relevant options, config content digest, target path + content digest | Byte identity instead of mtime; `--jobs` excluded because it must not change results |
| D5 | Acquisition records (`vendor/cve/<id>/<tree>.acquisition.json`) pin the checked-out commit and per-path blob ids or absence reasons | Distinguishes verified deletion from incomplete acquisition |
| D6 | Fixed-side checks use the *image* of the annotated site under a difflib alignment, touching opcodes stored for audit | Stops an unrelated same-rule warning elsewhere in the fixed file from cancelling a detection |
| D7 | `site_removed` (fix deleted the file) is reported separately and is not discrimination; a "legacy-comparable" rate adds it back | A deleted file provides no negative sample |
| D8 | Umbrella CWEs at the site (20, 74, 77, 116, 664, 668, 669, 693, 697, 707, 710) → unresolved CWE relation; unmapped extensions → unsupported (a coverage miss) | Neither a detection nor a miss can be established; a language the tool cannot scan is a real gap |
| D9 | A finding longer than 25 lines localises by its start line only | A region-sized match does not localise a defect |
| D10 | Rules the engine cannot load are a config diagnostic (not a per-file failure), surfaced per run and failing `--strict` | opengrep 1.25.0 silently drops 29 Java/Kotlin rules under `--no-strict`; production does the same |
| D11 | Knowledge split: rule YAML (logic + existing metadata + `vygl_spec` pointer), class records `knowledge/classes/*.yaml`, one spec per rule `knowledge/specs/<lang>/<cat>/<name>.yaml`; generated docs join them | One authoritative place per fact; specs are outside `rules/` so engines never load them and the catalog `manifest.json` contract is unchanged |
| D12 | Separate pack identity (`packs/<id>/pack.lock.json`, digest over manifest, rules, specs, classes, examples, semantic tests, contract schemas); `validation.json` written by `pack test` is required for `reviewed` | Knowledge changes outside rule YAML must change identity; the reviewed label must rest on a recorded run |
| D13 | Semantic tests with engine-qualified annotations (`ruleid(opengrep)`) and executable limitations (`todoruleid`/`todook`) that fail when stale | Engines legitimately differ; documented limitations must not drift from behaviour |
| D14 | Normaliser rules N1–N5 (evidence ids must exist; safe claims need quoted non-comment code; invalid/insufficient/unlisted mitigations never credited; neutralisation conditions contradicted only via a credited mitigation; provider failures are errors) | "A model cannot establish a fact simply by asserting it"; misleading comments and ineffective sanitizers must not produce safe verdicts |
| D15 | Real inference only via explicit `--provider`; Anthropic adapter uses the official SDK, structured outputs, no sampling params, refusal fallbacks **off** by default (recorded when on) | No silent transmission; a fallback would change the model behind a verdict |
| D16 | `authored` provider: hand-written responses keyed by finding, identity says "not model output" | Offline demos/tests of the verifier protocol without pretending to measure a model |
| D17 | Repair validation = security tests + behaviour tests on the supplied example; the alert is recorded, never decisive | Demonstrated: an evasive candidate clears the alert and is insecure; 3 of 6 correct reference repairs are still reported |
| D18 | Pack cells are filled from framework-handler rules with HIGH/MEDIUM confidence; `-audit` companions are *deferred*, not included | They report broadly by design; including them would make "reviewed" mean "noisy but documented". Measured cost: the pack detects 2 of 43 development cases in its cells, the catalog 19 |
| D19 | A rule without a specification is assessed with its class record chosen by CWE (then related CWE); the prompt says the match establishes nothing | Lets investigation run on catalog and audit findings, which is where the recall is, without pretending they carry spec knowledge |
| D20 | `ingest/parity.py` replaces `make parity`; `ingest/known-unloadable-opengrep.txt` may only shrink | The old target discarded output; a new unloadable rule must fail CI, a fixed one must be noticed |
| D21 | `rule_parity.py` rescans files that were incomplete on either side (jobs 1, 180 s per rule) and reports differences confined to still-incomplete files as unresolved (exit 3), never as identical or different | Observed: under concurrent load a one-sided rule timeout on four gradio files looked like 16 new findings from a metadata-only change |
| D22 | Parity comparisons run on frozen snapshot copies of both rule versions (`--after-dir`); fixtures are found by rule id in the checkout | Observed: a rule edited while a comparison was running contaminated it |
| D23 | Evaluation contracts `vygl.eval-cases/1`, `vygl.eval-config/1` sit outside pack identity (`PACK_CONTRACTS`) | An evaluation change must not invalidate the pack's validation record |
| D24 | Arms A-E as in PROTOCOL.md; one call per case, arm and repeat; majority over 3 repeats with no-majority not correct; primary outcome defined only on adjudicated cases; wrong dismissals and unsupported `vulnerable` reported on all cases | Separates what derived labels can support (secondary outcomes) from what needs adjudication (correctness under the allowed evidence) |
| D25 | A guard refuses any model request containing the case id or the tree's absolute path; materialised trees get neutral names; evidence quoting a CVE id or fix commit is counted, not hidden | Case metadata must never reach a model; repository content legitimately can, and that exposure is reported |
| D26 | Reports print no decision for demonstration cases, authored or scripted responses, or subsets, and prefix development decisions with `exploratory:` | A plumbing run must not read as a finding |
| D27 | Replay serves repeated identical requests in recorded order, and an extra occurrence is an error | Repeats are identical requests; silently reusing one response would fake agreement |
| D28 | Held-out sets are checked before running: project-disjoint from the CVE corpus, full trees, human adjudication (`check_cases`) | The machine-checkable parts of the held-out procedure are enforced, not just documented |
| D29 | Ruleset `VERSION` 0.4.0 → 0.4.1 (patch: rule edits only); tooling 0.5.0rc1; pack 0.1.0-rc.1 | The README's semver policy: rule edits are a patch. Metadata on 30 rules plus one measured logic change (Koa `ctx.get`) |
| D30 | No top-level LICENSE is added; `docs/LICENSE-DECISION.md` plus a generated provenance inventory | The roadmap reserves the licence for the owner; no permission may be implied |
| D31 | One engine-coverage rule (`engine.covered_languages`): a `javascript` rule also targets TypeScript files, not the reverse. Target selection, the no-rules scan state, discovery and rule parity all use it. Scanner version bumped to 3, so cached no-rules records made under the old rule are not reused | Observed: both engines apply `languages: [javascript]` rules to `.ts` files on directory scans. The tool skipped them when a JavaScript-only rule ran alone, so findings depended on which other rules were selected |
| D32 | The normaliser merges engine results that are the same finding (same rule, file content and range) | opengrep reported one express string-concat match three times; duplicate ids break evidence, assessment and SARIF keys |

## M0 — reliable measurements

Implemented: `vygl_rules/engine.py`, `vygl_rules/eval/{cve,patchmap,acquisition}.py`,
`benchmark/score_cve.py` (v2, `--strict`, `--replay`, run records),
`benchmark/fetch_cve.py --record [--consult-parent]`, `benchmark/compare_v1_v2.py`,
method in [docs/eval/CVE-SCORING.md](eval/CVE-SCORING.md).

Checks run:
- `python3 -m pytest -q tests` (scorer, engine-state, patch-map tests; fake engine plus
  real opengrep 1.25.0 / semgrep 1.177.0).
- `python3 benchmark/fetch_cve.py --record --consult-parent`: 802 trees; 896 paths present
  (blob-verified), 2 fix-side files deleted by their fix commit (CVE-2024-9701,
  CVE-2024-12798), 1 vuln-side spec naming a post-rename path (CVE-2026-20613).
- First full v2 run (scorer 2.0, 2026-09-22): vygl detected 121 · not detected 180 ·
  unresolved 18; discriminated 71; site-level precision 65.1% / F1 49.7%; semgrep-rules
  detected 73, discriminated 42, F1 34.4%. `--replay` reproduced both summaries exactly.
- `benchmark/compare_v1_v2.py`: every change from v1 explained case by case (18 not
  detected → unresolved: 14 partial scans, 1 failed parse, 1 related CWE, 2 other; +7
  discriminated where a distinct warning elsewhere had cancelled a catch; −2 fixed scan
  partial; −1 site removed). Two v2 defects found this way and fixed (scorer 2.1):
  unmapped `.cshtml` was "missing" instead of "unsupported"; CWE-913/1321 were wrongly
  listed as umbrella CWEs.
- Committed baseline: `benchmark/runs/2026-09-23-baseline-v2` (scorer 2.1) — see the
  evidence ledger for numbers.

## M1 — contracts and six worked examples

Implemented: contracts `vygl_rules/contracts/*.v1.schema.json` (knowledge-class, spec,
pack, finding, evidence, assessment, repair-validation); `knowledge.py` (load +
cross-reference integrity), three class records, six specs, semantic tests
`knowledge/tests/<rule-id>/`, six runnable repair examples `examples/repairs/`, demo apps
`examples/apps/{flask-shop,fastapi-links,node-api}` with expected outcomes.

Checks run:
- `vygl-rules knowledge check` → 3 class records, 6 specs, 0 errors; dangling-reference
  rejection tested (`tests/test_evidence_knowledge.py`).
- Metadata-only change (`metadata.vygl_spec` on the six seed rules) measured with
  `benchmark/rule_parity.py`: identical detections on opengrep and semgrep over 6
  fixtures, 6 semantic-test files and 467 real-CVE files
  ([docs/evidence/parity-m1-vygl-spec-metadata.json](evidence/parity-m1-vygl-spec-metadata.json)).
  `manifest.json` regenerated (`0.4.0+a56939213e13`).
- `vygl-rules pack test` → 6/6 rules pass semantic tests on both engines; 6/6 repair
  examples sound. `pack check` → 0 errors.
- End to end (`tests/test_pipeline.py`): all 17 demo findings reach their expected verdicts,
  deterministic and authored; the two deliberately fooled responses are downgraded.

## M2 — reviewed pilot pack

`packs/reviewed/pack.yaml`: 30 rules, 5 per cell (Python and JS/TS × SQL injection, SSRF,
path traversal), each with a spec, semantic tests and an `author-self` review. There are
231 candidate dispositions: 30 included, 113 deferred (mostly `-audit` companions and
rules needing work), 88 excluded (wrong class or language, duplicates), each with a
reason.

Checks run:
- `vygl-rules knowledge check` → 3 class records, 30 specs, 0 errors.
- `vygl-rules pack test` → 30/30 rules pass on opengrep 1.25.0 `--taint-intrafile` and
  semgrep 1.177.0 (record `packs/reviewed/validation.json`). Re-run with semgrep 1.165.0
  (the CI pin) → 30/30 (`--no-write`).
- Two positive-control probes corrected. They had never fired on the lines they
  claimed (see the ledger).
- Metadata-only change on the 24 further rules: **identical** detections on opengrep
  1.25.0 (fixtures 342, semantic tests 132, CVE files 53) and semgrep 1.177.0 (342, 131,
  42), across 24 fixtures, 25 semantic-test files and 467 CVE-corpus files. After the
  low-concurrency retry, no file was left incomplete
  ([parity-m2-vygl-spec-metadata.json](evidence/parity-m2-vygl-spec-metadata.json)). The
  first attempt reported 16 "added" findings, all in four gradio files whose "before"
  scan had timed out under concurrent load. A second attempt was contaminated by an
  edit to the Koa rule made while it ran. Both led to D21/D22, and the committed record
  is the third run, on frozen snapshots.
- Recall cost of narrowness: in its six cells the pack detects the annotated defect in
  2 of 43 development cases, the whole catalog in 19 (mostly `-audit` rules). Recorded
  in `docs/pack/README.md`. This motivated D19.

## M3 — portable integration

CLI `vygl-rules` (discover, inspect, scan, evidence, assess, investigate, validate-repair,
export, pack, knowledge, docs, serve) and an MCP stdio wrapper (`vygl-rules serve`), both
built on `vygl_rules/runner.py`. Providers: none (default), authored, replay, a
recording wrapper, a budget wrapper, anthropic (official SDK, optional), and
openai-compatible (stdlib). Checks: `tests/test_pipeline.py`, `tests/test_mcp.py` and
`tests/test_assess.py`. Provider unavailable, malformed output, missing recording,
exhausted budget and a missing SDK all produce errors, never safe verdicts. Live
provider run: **not performed** (no credentials, no budget authorised).

## M4 — evaluation

Implemented: [docs/eval/PROTOCOL.md](eval/PROTOCOL.md) (questions Q1–Q5, primary and
secondary outcomes, budgets, decision rules, power); contracts `vygl.eval-cases/1` and
`vygl.eval-config/1`; `vygl_rules/eval/investigation.py` (runner, guard, estimate,
scoring, statistics, report); `benchmark/eval_investigation.py` (run, score, estimate,
materialize); `benchmark/eval/build_dev_cases.py`; case sets `demo` (25, author-designed: every reviewed-pack finding in the three demo apps)
and `dev` (86 derived from the CVE baseline: 71 vulnerable side, 15 fixed side, 19
projects, 5 from rules with a spec); four frozen configurations.

Checks run:
- `tests/test_eval.py` (26 tests): contracts; dev cases regenerate identically;
  statistics against known values (McNemar, Holm, Wilson, the protocol's sample-size
  table); majority and ties; operational failures stay in the denominator; decision
  rule; no decision for plumbing runs; guard; replay of repeats; held-out constraints;
  all five arms end to end with a scripted provider; an unreproduced finding counts as
  an operational failure.
- Demonstration run (`make eval-demo`, authored responses): arm A 23/25 correct. The
  two deliberately wrong responses are downgraded to `unresolved` and scored incorrect.
  Arm E is 1/25 (it answers `unresolved` everywhere). No decision is printed. The first
  run on the extended set found 5 findings "not reproduced". JavaScript-only rules scanned
  on their own skipped `.ts` files that both engines apply them to. Fixed (D31).
- Development run, deterministic arm (`benchmark/eval/runs/2026-09-23-dev-deterministic`):
  86/86 findings reproduced, all `unresolved`, 0 wrong dismissals, 0 unsupported
  `vulnerable`. Sparse trees averaged 1.0 file read per finding.
- Estimate for the first live run (`benchmark/eval/estimates/dev-live-anthropic.json`,
  computed by rendering every request): 1,032 calls, 10.4 M input characters (about
  2.6–3.5 M tokens), about $52 typical and $430 upper bound at recorded list prices.
  Arms A and C send almost identical requests on these cases (81/86 findings have no
  spec). Q2 is only informative on specified rules.

Not done (external): the live run (owner's budget); held-out collection with human
adjudication; the human sample check of cited evidence (protocol section 3).

## M5 — release candidate

Implemented:
- README rewritten: the status table, measured numbers with their limits, and
  historical results marked historical. "100% test-verified", "provably sound" and
  "guaranteed to load" were removed.
- [USAGE.md](USAGE.md), [REPRODUCE.md](REPRODUCE.md), [MIGRATION.md](MIGRATION.md)
  (including deprecation rules), [LICENSE-DECISION.md](LICENSE-DECISION.md) and a
  generated [provenance inventory](provenance/INVENTORY.md)
  (`ingest/provenance_inventory.py`).
- [CONTRIBUTING.md](../CONTRIBUTING.md) with a worked example carried out for real:
  Koa `ctx.get()` as an SSRF source. Regression tests failed first, then passed after
  the fix; spec revision 2; parity record `docs/evidence/parity-contrib-koa-ctx-get.json`.
- PR and issue templates. Makefile targets `tooling-test`, `knowledge-check`,
  `pack-check`, `pack-test`, `docs-check`, `eval-demo`; `make check` includes them. CI
  installs the package, runs the new checks and pytest, and re-runs the pack's semantic
  tests with `--no-write`. Routine CI needs no paid model and no private checkout.
- `vygl-rules pack test --rule <id>` (a subset never writes the validation record).
- STATS.md regenerated (2,070 rules). `VERSION` 0.4.1.

Checks run for the release candidate (2026-09-23, after every change above):
- `python3 -m pytest -q tests` → 114 passed, with engine tests on opengrep 1.25.0.
- `vygl-rules pack test` → 30/30 rules pass (validation record rewritten). `pack lock`
  → `reviewed@0.1.0-rc.1+1e83c1cbae5f`; `pack check` → 0 errors, 0 warnings.
- `semgrep --test --strict --config rules rules` on semgrep 1.165.0 → 2,070/2,070.
- `ingest/lint.py rules` → 0 errors (92 warnings, unchanged). NOTICE, manifest
  (`0.4.1+bf28821988fd`), knowledge, docs and provenance inventory are fresh.
  `build_dev_cases.py` reproduces `dev.yaml` byte for byte.
- `ingest/parity.py` → 29 known unloadable, 0 new. This was run before the Koa change;
  the changed rule loads on opengrep (its pack test ran with no unloadable diagnostic).
- The development deterministic run was re-run after D31/D32. Outcomes are identical to
  the first run, and the committed record is the re-run.
- The wheel builds and installs. It ships 9 contracts and 2 prompts, and the console
  script runs outside the checkout. It needs the checkout's data via `--root` or
  `VYGL_RULES_ROOT`, as documented.

## Open issues

- 29 catalog rules (19 Java, 10 Kotlin) do not load on opengrep 1.25.0. They are listed
  in `ingest/known-unloadable-opengrep.txt`, and the parity gate fails on any new one.
- `semgrep --test --strict` fails one Solidity rule (`keeper-network-spot-oracle`) on semgrep 1.177.0. On 1.165.0, the CI pin, all 2,070 pass (run 2026-09-23 after the Koa change). The failure is an engine-version difference, not a CI failure, but it will surface when the pin is bumped.
- ATTRIBUTION.yaml counts 217 vendored rules, but 214 files carry `vygl_provenance:
  vendored` (provenance inventory).
- The committed baseline's `run.json` lists `EADME.md` among its dirty paths: stripping
  git's porcelain output cut the first path's first character. Fixed in
  `benchmark/score_cve.py`; the historical record is left as written.
- Other Koa rules (`path-traversal-koa-send`, `sql-injection-audit`) may share the
  `ctx.get()` gap. Not examined.
- **Pack rules overlap.** On `examples/apps/node-api`, three reviewed SQL-injection rules
  (pg, mysql, express string-concat) report the same two lines, and three path-traversal
  rules report the same sites. The mysql rule fires on a pg pool. Each finding is
  investigated against its own rule's evidence, and the demo covers all 25. The pack
  neither consolidates overlapping findings nor narrows rules to their library. Both are
  candidates for the next pack revision.

## Next executable step

For the owner: choose the licence (LICENSE-DECISION.md), and decide whether to
authorise the first live evaluation (benchmark/eval/README.md gives the command and
estimate). For engineering: collect held-out cases per the procedure in
benchmark/eval/README.md, with a human adjudicator. Then run the frozen configurations
on them, with two model families and three repeats.
