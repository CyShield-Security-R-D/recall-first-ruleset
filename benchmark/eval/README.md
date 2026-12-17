# Investigation evaluation (M4)

The protocol, including questions, outcomes, budgets, decision rules and sample-size
reasoning, is in [docs/eval/PROTOCOL.md](../../docs/eval/PROTOCOL.md). This directory
holds the frozen inputs and the runs.

```
cases/demo.yaml            25 demonstration cases: every reviewed-pack finding in the demo apps (plumbing only)
cases/dev.yaml             86 development cases from the real-CVE corpus (derived labels)
configs/*.yaml             frozen configurations (vygl.eval-config/1)
estimates/*.json           offline resource estimates for configurations not yet run
runs/<date>-<config>/      run.json, cases.json, outcomes.jsonl, assessments and evidence
                           (gzip), summary.json, report.md
```

Code: `vygl_rules/eval/investigation.py`; CLI: `benchmark/eval_investigation.py`;
case builder: `build_dev_cases.py`; tests: `tests/test_eval.py`.

## What has been run

| Run | Cases | Arms | Provider | What it shows |
|---|---|---|---|---|
| `make eval-demo` (not committed; reproducible) | demo, 25 | A, E | authored (hand-written) | Plumbing. A: 23/25 correct, E: 1/25. Two authored answers are deliberately wrong: one trusts a misleading comment, one credits quote doubling. Normalisation turns both into `unresolved`, so they score as incorrect. Comparisons print no decision. |
| [`runs/2026-09-23-dev-deterministic`](runs/2026-09-23-dev-deterministic/report.md) | dev, 86 | E | none | The deterministic assessor answers `unresolved` for all 86 findings: 0 wrong dismissals, 0 unsupported `vulnerable`. 81 of the 86 findings come from catalog rules without a specification, whose match establishes no condition by itself. Without a model or human, the whole triage burden remains. |

No model has been evaluated. No provider credentials or paid budget are authorised for
this work (ROADMAP.md: the owner decides any paid evaluation budget).

## The first live run: exact commands and estimate

Development cases, all five arms, one Anthropic model with three repeats
([configs/dev-live-anthropic.yaml](configs/dev-live-anthropic.yaml)):

```bash
python3 -m pip install -e '.[anthropic]'          # official SDK; credentials resolved by it
python3 benchmark/eval_investigation.py run \
    --config benchmark/eval/configs/dev-live-anthropic.yaml \
    --out benchmark/eval/runs/$(date +%F)-dev-live-anthropic \
    --record benchmark/eval/runs/$(date +%F)-dev-live-anthropic.recording.jsonl \
    --allow-remote
# offline re-scoring and replay later:
python3 benchmark/eval_investigation.py score benchmark/eval/runs/<dir>
```

Resource estimate, computed offline by rendering every request
(`benchmark/eval_investigation.py estimate`, saved in
[estimates/dev-live-anthropic.json](estimates/dev-live-anthropic.json)):

| Quantity | Estimate |
|---|---|
| Model calls | 1,032 (86 cases × 4 model arms × 3 repeats); the budget cap in the config is 1,100 |
| Input | 10.4 M characters, about 2.6–3.5 M tokens at 3–4 characters per token |
| Output | 1.5 M tokens at about 1,500 per call. The upper bound is 16.5 M if every call used the 16,000-token maximum, which would make every call a truncation error. |
| Cost at the recorded list price ($5 / $25 per M tokens, `vygl_rules/providers/__init__.py`) | about **$52** typical; **$430** upper bound |
| Wall clock | not estimated; calls run sequentially, one per case, arm and repeat |

On these development cases, arms A and C send almost identical requests (1,058,815 vs
1,058,972 characters over the 86 cases). Only 5 of the 86 findings come from rules that have a specification,
and without one rule-directed collection falls back to the generic plan. Q2 (generic vs
rule-directed retrieval) is therefore informative only on the specified-rule subset.
This is one more reason the development run is exploratory.

A second model family uses [configs/dev-live-second-family.yaml](configs/dev-live-second-family.yaml)
after `model` and `base_url` are filled in, *before* the run. The run record digests the
configuration.

## Held-out collection procedure

The development cases cannot answer the protocol's questions. They are too few, the
corpus shaped the rules, and no case is adjudicated for resolvability. A held-out set is
built as follows. `check_cases()` refuses to run a `held-out` set that breaks the
machine-checkable parts.

1. **Sources.** Public fixing commits in repositories that are *not* in
   `benchmark/groundtruth/cve/`, dated after the evaluated models' stated training
   cutoffs where known, for the three knowledge classes in Python and JavaScript or
   TypeScript. Negatives are the same sites at the fixing commit, plus findings the
   rules report elsewhere that a human adjudicates.
2. **Findings.** Scan the full tree at each commit with the rules under evaluation.
   Record every finding at the annotated site, and a random sample of the others, as
   cases (`locator`), without looking at any arm's output.
3. **Trees.** Materialise full trees with
   `benchmark/eval_investigation.py materialize --cases FILE --trees DIR`. It performs a
   shallow git fetch and checkout with hooks disabled and runs no project code. Trees get
   neutral names.
4. **Adjudication.** A human who is not the evaluated system's author labels `status`,
   `resolvable` and `expected_verdict` from the tree alone, using the permitted
   operations and budget. A second human re-labels a random 20%. Disagreements are
   reconciled and both labels are kept. The exposure record says who has seen which
   labels. A model is never an adjudicator.
5. **Freeze.** Commit the case file. Its git blob id is recorded in every run. Then run
   the frozen configurations. If an arm or the protocol changes after held-out results
   are seen, the run becomes exploratory.
6. **Size.** At least 100 adjudicated cases to detect a 15-point paired difference, and
   about 230 for 10 points (PROTOCOL.md section 6). Report the minimum detectable effect
   for the n actually collected.
