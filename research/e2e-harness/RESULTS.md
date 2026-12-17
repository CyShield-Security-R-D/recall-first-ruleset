# Reproduction record — vygl-rules §5 (rules + LLM verifier)

## Provenance (what this run used)

| Input | Value |
|---|---|
| Ruleset bundle | `vygl-rules 0.2.0+01cfc569010b` (post source-anchoring) |
| Scan engine | `opengrep 1.25.0`, `--taint-intrafile --no-strict` |
| Corpus | OWASP Benchmark 1.2 — 2,740 labeled Java testcases |
| Verifier | Vigil `llm_service.py` prompts/parse/providers, **vendored verbatim** |
| Verifier model | OpenRouter `qwen/qwen3-coder-next`, `temperature=0.1` (the §5 reference model) |
| Run date | 2026-07-05 |
| Transport | full run: 4-provider round-robin (Ionstream/Parasail/StreamLake/Novita); spread runs 2–3: Ionstream+Parasail (cost control). Round-robin is a **transport-only** change — prompts/parse stay byte-identical (fidelity gate still passes). |

## Fidelity gate (the "100% similarity" guarantee)

`make verify-fidelity` → **13/13 tests pass** (`make test` → **16/16**, adding the
scorer-parity tests). Every prompt/parse function (`_get_system_prompt`,
`_build_user_prompt`, `_parse_llm_response`) and the dataflow normalizer produce
output **byte-identical to the live Vigil functions** across SAST/SCA/secrets/
container fixtures, and all 6,601 real scanned findings build byte-identical
prompts vs live Vigil. The per-testcase scorer is proven identical to
`vygl-rules/benchmark/score_e2e.py`. If Vigil's prompt ever drifts and
`scripts/sync_from_vigil.py` hasn't been re-run, this gate fails.

## RAW ruleset-alone (real — reproduced here)

Scan → score, no verifier. **6,601 findings** on 2,740 testcases:

| | recall | prec | F1 | FPR | Youden |
|---|--:|--:|--:|--:|--:|
| **OVERALL (per-testcase)** | **92%** | 80% | 86% | 25% | 67 |

Per category: crypto/securecookie/weakrand 100%, cmdi 91%, sqli 94%, xss 97%,
pathtraver 90%, trustbound 73%, hash 69%. **Per-finding precision: 2,796
on-class TP / 6,601 = 42%.**

**Recall matches BENCHMARKS.md §5's RAW recall (92%) exactly.** Precision/FPR are
*higher* than §5's raw (66% / 51%) for two reasons, both expected: (1) this is
the **post-source-anchoring** bundle (the Wave-2 remediation cut false positives),
whereas §5 measured the pre-remediation ruleset; (2) **opengrep's intrafile taint
under-tracks a few rules vs the semgrep CLI**, lowering both recall-noise and FPR.
So the RAW side of §5 reproduces faithfully, and the delta is explained by
ruleset version + engine, not by pipeline infidelity.

## Post-verifier (real — reproduced 2026-07-05)

Full run: all **6,601 findings** verified with `qwen/qwen3-coder-next`
(6,506 unique after fingerprint dedup; 0 errors after a 3-finding retry).

### Per-testcase — the headline §5 table

| OVERALL (per-testcase) | recall | prec | F1 | FPR | Youden |
|---|--:|--:|--:|--:|--:|
| **RAW** (rules only)   | 92% | 80% | 86% | 25% | 67 |
| **POST-VERIFIER**      | **92%** | **82%** | **86%** | **22%** | **70** |

Confusion: RAW `TP=1302 FP=327 FN=113 TN=998` → POST `TP=1296 FP=286 FN=119 TN=1039`.
Per-category post-verifier movers: `xss` prec 71→**78%** (FPR 48→32%), `ldapi`
FPR 44→**38%**, `sqli` prec 79→80%; recall unchanged in every category except
`trustbound` (73→69%) and `sqli` (94→93%).

### Verifier impact

- **Recall preserved:** the verifier discarded **6 of 1,302** correctly-detected
  real bugs = **0.5%** (§5 reference: 0.7%). The second stage almost never
  manufactures the false negatives the design exists to avoid.
- **Precision recovered:** per-testcase FP `327 → 286`; per-testcase precision
  `80 → 82%`, FPR `25 → 22%`, Youden `67 → 70`.

### Per-finding precision (every finding = a decision — the Table-2 metric)

| | on-class TP / surfaced | precision |
|---|--:|--:|
| **RAW** | 2,796 / 6,601 | **42%** |
| **POST-VERIFIER** | 2,664 / 5,439 | **49%** |

The verifier dropped **1,162 findings** (1,030 FP, 132 on-class TP) — a **4.7%**
per-finding TP-discard rate. This +7-pt per-finding gain reproduces the
**same-magnitude** improvement §5 reports (its 19→27%, +8 pt); the higher
*absolute* level (42→49% vs 19→27%) is the post-source-anchoring bundle + opengrep
delta already explained in the RAW section above — not a pipeline difference.

### Spread (temperature 0.1 is not deterministic — N=3)

Re-verified an identical **816-finding random subset** three times. Per-finding
precision on that subset:

| run | per-finding precision |
|---|--:|
| run 1 (full-corpus, mixed providers) | 47.4% |
| run 2 (Ionstream+Parasail) | 48.0% |
| run 3 (Ionstream+Parasail) | 47.8% |

**mean 47.7%, range 0.6 pt.** Verdict-level: **96.0% 3-way unanimous** agreement
(783/816); TP-rate 81.5–82.7%. The pipeline is highly reproducible run-to-run.
(Subset RAW per-finding precision is 40.9%, so the ~+7-pt verifier gain holds on
the subset too.)

To reproduce:

```bash
export VYGL_AI_PROVIDER=openai_compatible
export VYGL_AI_BASE_URL=https://openrouter.ai/api/v1
export VYGL_AI_MODEL=qwen/qwen3-coder-next
export VYGL_AI_API_KEY=sk-or-...
make scan                                 # -> out/findings.json (6,601)
python -m scripts.verify_ckpt --findings out/findings.json --ckpt out/verdicts.jsonl
python -m scripts.expand_verdicts --findings out/findings.json --ckpt out/verdicts.jsonl --out out/scoreshape.json
python -m pipeline.score_e2e out/scoreshape.json --gt vendor/benchmark/expectedresults-1.2.csv
```

`scripts/verify_ckpt.py` checkpoints every verdict to a JSONL (resumable) and
round-robins the model's OpenRouter provider endpoints for throughput —
default routing serves this model ~serially (~5.4 s/call → ~10 h); round-robin
across 4 providers is ~16× (full run ≈ 3.5 h). The stock `make benchmark`
(serial `verify_finding`) produces identical verdicts, just slower.

## Second labelled corpus — DVBank Lab (2026-07-05)

A second end-to-end run on **[DVBank Lab](https://github.com/mamgad/DVBLab)** (a deliberately-
vulnerable Flask + React app, 53-vuln line-verified answer key), same verifier
(`qwen3-coder-next`), `opengrep 1.25.0`, vygl vs Semgrep Community. Full write-up:
`vygl-rules/docs/DVBLAB-COMPARISON.md`.

| tool | raw | verifier TP | verifier FP | **% cleared** | recall (CWE-aligned, 53 vulns) |
|---|--:|--:|--:|--:|--:|
| **vygl** | 372 | 165 | 206 | **55%** | **29/53 = 55%** |
| **Semgrep CE** | 82 | 79 | 3 | **4%** | 17/53 = 32% |

Why this matters for the reproduction: the OWASP §5 caveat below notes the verifier's clearance is a
*floor* because OWASP's secure twins are adversarial decoys. DVBank Lab is the complementary
datapoint — its noise is honest rule-mismatch (`paramiko.sftp-*` with no paramiko in the app;
`fastapi.*` rules on a Flask app), so the verifier clears **55%** of vygl's raw findings (vs ~12% on
OWASP) while keeping every real crypto/injection/RCE/SQLi finding at 0 FP. **Cross-validated:** an
independent manual sink adjudication found 52% off-sink FP, matching the verifier's 55% clearance.
vygl wins recall (55 vs 32); Semgrep's one unique catch is a server-rendered stored-XSS vygl's Python
rules don't express. (Still not the "real-fix precision" corpus the caveats call for — DVBank Lab is
deliberately vulnerable — but it is a second, non-adversarial labelled point.)

## Honest caveats

- **"100% fidelity" is the pipeline, not the verdicts.** `temperature=0.1` is not
  deterministic, so the reported numbers are a spread, not a fixed point — measured
  here as **47.7% ± 0.3 pt** per-finding precision with **96% unanimous** verdict
  agreement over N=3 (above). Absolute figures will move a little run-to-run.
- Replicates the **worker/auto-verify path** (raw 10-line snippet, no ±40-line
  enhanced context) — the path §5 used. The synchronous on-demand path differs.
- Exact §5 numbers need the **same model** (`qwen3-coder-next`), **same bundle**
  (content hash above), and **same engine** (opengrep). Change any and the
  absolute numbers move; the *pipeline* stays faithful.
- The verifier confirmed ~89–94% of on-class findings on OWASP's *adversarial*
  safe twins (per §5) — so post-verifier precision on this benchmark is a floor,
  not production precision. A real-fix corpus (e.g. DVWA `impossible` variants) is
  the fair precision test and is future work.
