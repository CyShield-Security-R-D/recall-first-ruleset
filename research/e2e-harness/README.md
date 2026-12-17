# e2e-harness — reproduce the paper's §5.3 (rules + LLM verifier)

The **reproduction artifact** for this repository's paper (*Recall-First Static
Analysis with LLM-Based False-Positive Verification*, §5.3 / RQ2). It is an
**independent, 100%-fidelity replica of the Vigil AI-verification pipeline** —
scan → per-finding LLM verification → score — that reproduces the end-to-end
result **without the Vigil platform** (also mirrored in
`vygl-rules/docs/BENCHMARKS.md §5`).

The paper states the labelled end-to-end result "is reproduced by the released
harness" — **this is that harness.** (Until now the §5 numbers were pulled by
hand from the live platform API; there was no offline harness, so they were not
independently reproducible. This closes that gap.) It runs the *same* pipeline
with the *same* prompts, params, and parsing as the platform, on your machine.

## What "100% fidelity" means (and doesn't)

- **The pipeline is byte-identical to Vigil.** The prompt-building, response
  parsing, provider calls, and scan-time finding construction are **vendored
  verbatim** from `~/vigil` (`scripts/sync_from_vigil.py` slices the exact
  functions), and `tests/test_fidelity.py` **asserts byte-identical output
  against the live Vigil functions** — it fails if Vigil ever drifts. That is the
  guarantee.
- **The verdicts are not bitwise-reproducible.** LLMs at `temperature=0.1` are
  not deterministic and providers don't promise reproducibility. Absolute numbers
  will be *close* run-to-run but not identical — report a mean ± spread over N
  runs, not a single fixed figure.
- Exact §5 reproduction also requires the **same model** (`qwen3-coder-next`), the
  **same vygl-rules bundle** (pinned by `manifest.json` content hash), and the
  **same engine** (opengrep).

## Independence

At **runtime** the harness imports **nothing** from Vigil (verify:
`grep -rn "import vigil" verifier scan pipeline` → nothing). It needs only
`opengrep`, a pinned `vygl-rules` bundle, and an LLM endpoint. Vigil is needed
only at **test time**, to *verify* fidelity — and only if you want to.

## Layout

```
verifier/_vendored.py   # AUTO-GENERATED verbatim from Vigil (prompts + parse + providers)
verifier/{prompts,providers,verify,config}.py   # public API + orchestration
scan/_vendored_scan.py  # AUTO-GENERATED verbatim (opengrep dataflow normalizer)
scan/opengrep_scan.py   # run opengrep, build the finding dict == Vigil opengrep.py
pipeline/run.py         # scan | verify | all
pipeline/score_e2e.py   # per-testcase (== vygl-rules) + NEW per-finding precision
tests/test_fidelity.py        # GOLDEN: byte-identity vs live Vigil (the fidelity gate)
tests/test_scorer_parity.py   # per-testcase scoring == vygl-rules score_e2e
scripts/sync_from_vigil.py    # re-vendor from ~/vigil after a platform change
```

## Quick start

```bash
pip install -e '.[dev]'            # httpx, json-repair, pyyaml, pytest
make sync                          # (re)vendor from ~/vigil
make verify-fidelity               # THE gate: byte-identity vs live Vigil

# offline plumbing check (no credentials — deterministic mock verdicts):
VYGL_AI_PROVIDER=mock VYGL_AI_MODEL=mock make scan verify score

# the real reproduction (needs the reference model):
export VYGL_AI_PROVIDER=openai_compatible
export VYGL_AI_BASE_URL=https://openrouter.ai/api/v1
export VYGL_AI_MODEL=qwen/qwen3-coder-next
export VYGL_AI_API_KEY=sk-or-...
make benchmark                     # scan + verify + score → the §5 tables
```

Config keys mirror Vigil's per-org `settings['ai']` (see `verifier/config.py`).
Providers: `openai`, `openai_compatible`, `anthropic`, `bedrock`, plus `mock`.
See **[RESULTS.md](RESULTS.md)** for the reproduction record and honest caveats.
