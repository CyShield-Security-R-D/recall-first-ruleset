# Evidence ledger

Every claim in this project's public entry points and in the research write-ups that
the M0 work could check, with its current status. Statuses:

- **reproduced**: recomputed here and matches.
- **superseded**: recomputed with corrected measurement or data; the new figure replaces it, and the old one stays in the history below.
- **estimated**: computed here, but on data that limits what it can support (for example, a development corpus).
- **unresolved**: not re-checked here, or not checkable from this repository.

Nothing below is a new independent evaluation. The real-CVE corpus
(`benchmark/groundtruth/cve/`) was inspected and used to make rule changes, so every number
on it is **development evidence**. Research history is preserved unedited in
`../vygl-research` (RECALL-LOOP.md, `artifacts/six-configurations.html`) and in this
repository's git log. This ledger records which of those claims still stand.

Recorded 2026-09-23. Engines: opengrep 1.25.0 (production mode `--taint-intrafile`),
semgrep 1.177.0 (CI pins 1.165.0).

## Real-CVE corpus (n = 319 eligible of 401)

| Claim (source) | Status | Evidence |
|---|---|---|
| vygl TP 121 / FN 198 / FP 106 / TN 213; semgrep-rules 73 / 246 / 56 / 263 (RECALL-LOOP §14.1) | **reproduced** under scorer v1, from its cache and again from a fresh v1 rescan after the cache key changed | `python3 benchmark/score_cve_v1.py --confusion --compare` |
| Per-rule "discriminating recall" 67/319 (21.0%) vs 40/319 (12.5%) (§14.1) | **reproduced** under v1; **superseded** by v2: 71 (22.3%) vs 42 (13.2%) | `benchmark/runs/2026-09-23-baseline-v2`; per-case changes in `python3 benchmark/compare_v1_v2.py RUN_DIR` |
| FP 106 "asserting a vulnerability that no longer exists" (§14.1, score_cve.py docstring) | **superseded**: v1 counted any same-CWE finding anywhere in the fixed file. At the image of the fixed site, vygl has FP 65; 75 cases have right-family findings elsewhere in the fixed file that are *unadjudicated* | v2 site-level confusion; [CVE-SCORING.md](eval/CVE-SCORING.md) |
| Precision 53.3%, F1 44.3% vs 56.6%, 32.6% (§14.1) | **superseded**: site-level precision 65.1% / F1 49.5% (vygl) vs 66.4% / 34.4% (semgrep-rules) | as above |
| Detection 121 (37.9%) vs 73 (22.9%) | **reproduced** by v2 as a detection count (121 and 73). v2 additionally marks 16 vygl and 4 semgrep-rules cases **unresolved** (partial or failed scans, or only an umbrella CWE at the site), which v1 scored as misses | `outcomes.*.jsonl` in the run directory |
| "p = 0.004" discriminating recall, "p = 0.00004" TP recall (§14.1) | **estimated** again on v2 outcomes: exact McNemar, discrimination 35 vygl-only vs 6 semgrep-only (p ≈ 4.9e-6), detection 64 vs 16 (p ≈ 5.9e-8). Discordant cases come from 35 and 6 distinct repositories. Development-corpus result; not an independent evaluation | computed from the committed run's outcomes |
| "Six silent-skip defects, all flattering" (§14.4) | **superseded / extended**. v1 also cached failed invocations (invalid config, missing target) and rule timeouts as clean results. It credited deleted fix-side files as quiet, and let a same-rule warning anywhere in the fixed file cancel a detection. On this corpus: 7 detections had been cancelled by distinct warnings elsewhere; 64–66 files are partial scans; 4 files cannot be parsed by either engine; 2 fixes delete the file | `tests/test_scorer_regressions.py` pins each defect; `compare_v1_v2.py` output |
| "An unversioned cache key that would have replayed pre-change findings" (§14.4) | **superseded**: v1's key used rule-file mtimes. It invalidated on a no-op edit (observed: adding descriptive metadata forced a full v1 rescan) and could serve stale results after an mtime restore. v2 keys on content digests | `tests/test_engine_states.py::test_cache_invalidated_by_rule_content_not_mtime` |
| Usage-weighted recall 20% vs 12% (§14.1) | **superseded**: usage-weighted discrimination 21.6% vs 12.5% (v2) | run summary |
| "Path traversal and XSS … neither tool meaningfully detects either" (§14.3) | **reproduced in substance**: path traversal 18/45 detected but only 4/45 discriminated (v2); XSS 1/25 | run summary, by class |

The roadmap snapshot's partial-scan counts can shift by a few between runs. Rule timeouts
depend on machine load, which is why timeouts are never cached. Two runs of the same
configuration gave 64 and 66 partial targets. Every case's scan state is in the run
record.

## Verifier (research harness, saved outputs)

| Claim (source) | Status | Evidence |
|---|---|---|
| Deployed policy (drop any `false_positive`): TP 101 / FP 70, F1 41.2%; 20 real detections lost, 36 post-fix FPs cleared (§15) | **reproduced** exactly from `../vygl-research/e2e-harness/out/cve_verdicts_v319.detail.json` | `python3 scripts/cve_verify.py score --verdicts out/cve_verdicts_v319.detail.json` (research checkout, read-only) |
| Confidence gate: F1 43.5% (§15) | **reproduced** | `scripts/cve_verify.py policies` |
| "451 true_positive / 594 false_positive / 167 uncertain" of 1,213 (§15) | **superseded**: the file holds 452 / 594 / 167 (sums to 1,213); an off-by-one in the write-up | same file |
| The verifier improvement at n=168 "should not have been reported" (§15) | **reproduced in substance**: at n=319 no policy beats verifier-off (44.3%) under v1 scoring | as above |
| Verifier effect under v2 site-level scoring | **unresolved**: the saved verdicts are per finding and file-level; re-scoring them at the fixed site was not done | — |

## Rule catalog and quality gates

| Claim (source) | Status | Evidence |
|---|---|---|
| "1,833 research-grade rules", rule badges, STATS.md counts (README, STATS.md generated 2026-07-04) | **superseded**: 2,070 rule files. STATS.md regenerated 2026-09-23. The README now states 2,070 | `manifest.json`, `make stats` |
| "100% test-verified", "1833/1833 passing semgrep --test" (README) | **superseded**: 2,069 of 2,070 pass on semgrep 1.177.0; the Solidity rule `keeper-network-spot-oracle` fails. On semgrep 1.165.0 (the CI pin), 2,070 of 2,070 pass. A passing fixture shows the rule matches its fixture, not soundness. The README no longer makes the claim | `semgrep --test --strict --config rules rules` |
| "Provably sound" (README) | **superseded**: fixtures demonstrate behaviour on examples. They do not prove soundness (roadmap boundary) | — |
| "A rule that lints clean loads in production" (README, RULE-SCHEMA.md) | **superseded**: 29 rules (19 Java, 10 Kotlin) lint clean and do not load on opengrep 1.25.0; production drops them silently under `--no-strict` | `ingest/known-unloadable-opengrep.txt`, `python3 ingest/parity.py` |
| `make parity` confirms production compatibility (Makefile, CI) | **superseded**: the target ran the engine and discarded the output. opengrep exits 2 on the full catalog because of the 29 unparsable rules, and the target did not say which rules. Replaced by `ingest/parity.py`, which lists unloadable rules and fails on any not already recorded | `ingest/parity.py` |
| Positive-control probes "each caught a real regression before it shipped" (probes/README.md) | **superseded in part**: `pc_aiohttp_ssrf-outbound-request.py` never fired on any `ruleid:` line against the aiohttp rule, at 6749c1b or later, because it lacked the aiohttp import and `async def` the rule requires. Line 30 of `express_sqli_positive_control.js` never fired, because a one-parameter method is not a source. Both probes were corrected on 2026-09-23 and now pass on both engines; the other probes pass | pack semantic tests (`vygl-rules pack test`) |
| OWASP Benchmark 93% vs 88%; NodeGoat, DSVW, DVWA, DVBank Lab tables; verifier FP-rate 81%→73% (README, BENCHMARKS.md) | **unresolved**: not re-run in this work. They are historical development-set results (README already says the sets were tuned against) | — |
| Six-configurations study, application-code lead 90% vs 30% (p = 0.0042) (research artifact) | **unresolved**: depends on a private corpus of production repositories not available here | — |

## Reviewed pack, tooling and evaluation (new in this release)

| Claim | Status | Evidence |
|---|---|---|
| The 30 reviewed rules pass their semantic tests on opengrep 1.25.0 `--taint-intrafile` and semgrep 1.177.0 | **reproduced** (`validation.json`), and again on semgrep 1.165.0, the CI pin | `vygl-rules pack test`; `vygl-rules pack test --no-write` with semgrep 1.165.0 |
| Adding `metadata.vygl_spec` changes no detection | **reproduced** for all 30 rules (6 in M1, 24 in M2) on both engines, over fixtures, semantic tests and 467 CVE-corpus files | `docs/evidence/parity-m1-*.json`, `docs/evidence/parity-m2-*.json` |
| The reviewed pack alone detects the defect in 2 of 43 development cases in its cells; the catalog detects 19 | **estimated** (development corpus) | `docs/pack/README.md`, baseline run |
| With no model, the deterministic assessor leaves all 86 development findings `unresolved`, with 0 wrong dismissals | **reproduced** by the run record | `benchmark/eval/runs/2026-09-23-dev-deterministic/` |
| Model-assisted investigation improves on the conventional finding, generic retrieval, fixed local context or deterministic filtering | **unresolved**: no model has been run. The protocol, configurations and estimate are ready | `docs/eval/PROTOCOL.md`, `benchmark/eval/README.md` |
| Koa `ctx.get()` is now an SSRF source (the contribution example) | **measured**: on both engines, +1 fixture line and +2 semantic-test lines (the intended regression cases), nothing removed; 0 → 0 on 240 JavaScript/TypeScript CVE-corpus files, so no effect on the development corpus | `docs/evidence/parity-contrib-koa-ctx-get.json` |

## How to add to this ledger

Each row names the claim, its source, a status and the command or file that establishes
it. A number that changes because the measurement was corrected is marked superseded, and
the old value stays in its row. Never tune a scorer to recover an earlier headline.
