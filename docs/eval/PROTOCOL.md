# Evaluation protocol: investigation with rule knowledge (M4)

Status: **frozen for the first held-out run** on 2026-09-23. The protocol file's git blob id
is recorded in every run record (`protocol_sha`). Changing any decision below after
held-out outcomes have been seen makes that run exploratory. The change and its reason must
be written into the run report.

Implementation: `vygl_rules/eval/investigation.py`, CLI `benchmark/eval_investigation.py`,
frozen configurations in `benchmark/eval/configs/`, case manifests in `benchmark/eval/cases/`.

## 1. Questions

The primary task is **investigation**: given one static-analysis finding and bounded,
read-only access to the repository, decide whether it is a vulnerability, with evidence.
Rule selection (discovery) and repair are measured separately (§8), never folded into the
primary metric.

| # | Comparison | Arms | Held constant |
|---|---|---|---|
| Q1 | Conventional vs structured finding | `B` conventional.v1 vs `A` structured.v1 | same evidence bundle (rule-directed), model, token budget |
| Q2 | Generic vs rule-directed retrieval | `C` generic vs `A` rule-directed | structured.v1 prompt, model, evidence budget |
| Q3 | Fixed local vs gathered context | `D` fixed-local vs `A` rule-directed | structured.v1 prompt, model; retrieval cost reported |
| Q4 | Deterministic filtering vs AI assessment | `E` deterministic vs `A` | same evidence; E uses no model |
| Q5 | Same-engine vs deployed-stack comparison | detection only (not investigation) | see §7 |

## 2. Cases and ground truth

A case is one finding on one tree. Case sets follow the contract `vygl.eval-cases/1`
(`vygl_rules/contracts/eval-cases.v1.schema.json`) and configurations follow
`vygl.eval-config/1`. Evaluation contracts are not part of any pack's identity. A case
records the following fields.

- **source**: repository, commit and tree. For real CVEs, the vulnerable commit (the fix's parent) or the fix commit.
- **locator**: rule id, path and line. The runner re-scans the tree and must reproduce the finding. A finding it cannot reproduce is an operational failure and stays in the denominator.
- **truth.status**: `vulnerable`, `not_vulnerable` or `not_applicable`, with its basis. For CVE trees: a finding at the annotated site on the vulnerable commit is `vulnerable`. A finding at the fixed site's image on the fix commit is `not_vulnerable`, which assumes the maintainer's fix was effective.
- **truth.resolvable**: whether the allowed evidence (the tree, via the permitted operations and budget) is enough to establish the status. `null` means not yet adjudicated.
- **truth.expected_verdict**: the correct answer under that evidence. It is the status when resolvable and `unresolved` when not. `null` until adjudicated.
- **adjudication**: its kind, who labelled the case, when, and whether the label is disputed. Kinds: `derived` (taken mechanically from a fixing commit), `author-designed` (a fixture whose outcome its author chose), `human` (an independent human adjudicator). A model is never used as ground truth. Disputed labels are reconciled by a second human adjudicator, and both labels are kept.
- **exposure**: the collection date, who has seen the labels and fix diffs, whether the CVE is public, and a statement of residual training-exposure risk.
- **project**: the repository, used for clustering.

Model-visible inputs contain the repository tree (paths relative to its root), the finding,
the rule text and the knowledge records. Case ids, CVE ids, commit messages, fix diffs and
labels are never model-visible. The runner copies nothing from the case record into the
prompt. A guard refuses any request that contains the case id or the tree's absolute
path. Materialised trees get neutral directory names. Repository content can still name
a CVE, for example a comment in the fixed code. Such cases are counted and reported
(`evidence_mentions_refs`), not hidden.

**Development cases** (`benchmark/eval/cases/dev.yaml`) are built from the real-CVE corpus
by `benchmark/eval/build_dev_cases.py`. That corpus shaped the rules, so results on it are
development evidence. They are **not adjudicated for resolvability**: primary-metric
correctness is defined only on adjudicated cases.

**Held-out cases** must be project-disjoint from the development corpus: no repository in
`benchmark/groundtruth/cve/`. Fix commits must be dated after the evaluated models' stated
training cutoffs where known. Case trees must be full checkouts, not the sparse ones the
detection corpus uses. They must be frozen, with case-file hashes committed, before any
arm is run on them. The collector records exposure. If the collector (human or agent) will
also run or tune the evaluated system, the report says so.

## 3. Primary outcome

**Correct, evidence-supported investigations per assigned case**, within the budget in §4.

A case is **correct** when its verdict equals `truth.expected_verdict`. The verdict used
is the majority over repeats: a strict majority of the normalised verdicts, with errors
counted as a label of their own; without a strict majority the case is not correct. Every
definite verdict (vulnerable, not_vulnerable, not_applicable) is **evidence-supported by
construction**. Normalisation N1–N4 in `vygl_rules/assess.py` turns a verdict into
`unresolved` unless each deciding condition rests on the rule match, a deterministic
check, or cited code evidence the normaliser accepted. That covers structural support
only. Whether the cited evidence actually shows what is claimed is adjudicated by a human
on a random sample of at least 20% of definite verdicts per arm (stratified by arm). The
disagreement rate is reported with the result.

Denominator: every assigned case. Operational errors, unreproduced findings and
exhausted budgets count as not correct. Missing runs never shrink the denominator.

Correctly answering `unresolved` on an unresolvable case is correct. Answering
`unresolved` on a resolvable case is an **incomplete** investigation (not correct).

## 4. Budgets (fixed before the run)

| Budget | Value | Rationale |
|---|---|---|
| Model calls | 1 per case per arm per repeat | isolates the prompt/evidence effect; no agent loop |
| Output tokens | 16,000 max | the structured response is ≤ 2k tokens; headroom for reasoning models |
| Evidence | 200 files, 4 MB read, 120 lines per item | covers enclosing functions, callers and manifests in the development apps with no truncation |
| Wall clock | 600 s per call | provider timeout; a timeout is an operational error |
| Repeats | 3 per case per arm per model | non-determinism; the per-case outcome is the majority verdict, ties counted as not correct |

Each arm's report gives files and bytes read, input/output tokens, latency and estimated
cost (list prices recorded in `vygl_rules/providers/__init__.py`).

## 5. Secondary outcomes (all reported, none optimised in isolation)

- **Wrong dismissals**: truth `vulnerable`, verdict `not_vulnerable`/`not_applicable`. This is the costliest error and is reported for every arm with its CI.
- **Unsupported vulnerability claims**: truth `not_vulnerable`, verdict `vulnerable`.
- **Unsupported evidence assertions**: definite verdicts downgraded by normalisation (N1–N4 counts), plus human-judged incorrect citations in the sample.
- **Task completion**: share of assigned cases with a completed assessment.
- **Abstention**: `unresolved` on resolvable cases, and correct `unresolved` on unresolvable ones.
- **Costs**: retrieval (files, bytes), tokens, latency and money per case and per correct case.

## 6. Decision rules and power (fixed before held-out outcomes)

**Smallest useful improvement.** For Q1–Q4, A counts as **better** than the comparison
arm only if all of these hold:

- the paired difference in correct rate is at least **10 percentage points** (point estimate);
- its Holm-adjusted McNemar p is below 0.05;
- wrong dismissals do not increase: the upper 95% cluster-bootstrap bound of the paired difference in wrong-dismissal rate is at most +2 points.

A also counts as better when it has at most half the comparison arm's wrong dismissals,
the upper bound of that difference is below zero, and the lower bound of the
correct-rate difference is at least −2 points. The result is **no useful improvement**
when the upper bound of the correct-rate difference is below 10 points. Everything else
is **inconclusive**, including runs with fewer than two projects, where no cluster
interval exists. The rule is implemented in `decide()` in
`vygl_rules/eval/investigation.py`. The report prints no decision (`none: ...`) for
demonstration cases, authored or scripted responses, or a subset of a case set. On
development cases every decision is prefixed `exploratory:`.

**Analysis.** Paired by case, with the per-case majority verdict. Exact McNemar test on
correct/not correct. The 95% CI for the difference in rates uses a cluster bootstrap over
projects (10,000 resamples). Multiple comparisons: Holm correction over Q1–Q4.

**Sample size, justified from development evidence.** Exact paired power needs the
discordance rate ψ (the share of cases where the two arms disagree on correctness). No
development model run exists (§9). Taking ψ = 0.3 as a planning value, α = 0.05 and power
0.8, n ≈ [1.96·√ψ + 0.84·√(ψ − Δ²)]² / Δ² gives:

| Δ to detect | cases needed |
|---|---|
| 15 points | ≈ 102 |
| 10 points | ≈ 233 |

The development corpus provides at most a few dozen investigable cases in the three knowledge
classes. `build_dev_cases.py` prints the exact number. Any development-scale run is
therefore **exploratory**, and the held-out set must have ≥ 100 adjudicated, resolvable or
unresolvable-labelled cases to test a 15-point effect; 10 points needs ≈ 230. If fewer
cases are collected, the report states the minimum detectable effect for the actual n and
labels the result inconclusive when the CI includes both zero and the smallest useful
improvement.

**Model portability.** A claim that holds "across models" needs at least two model
families (e.g. an Anthropic model via `--provider anthropic`, and a second family through
`--provider openai-compatible`), each with 3 repeats. Fewer is reported as limited
evidence.

## 7. Detection comparisons (Q5, no model)

Same-engine vs deployed-stack comparisons use the CVE scorer (`benchmark/score_cve.py`):

- **Deployed stack**: vygl-rules on opengrep `--taint-intrafile` vs semgrep-rules on semgrep (the committed baseline).
- **Same engine**: both rulesets on semgrep (`--vygl-engine semgrep`). The difference between the two isolates ruleset effects from engine and integration effects.

Detection metrics are reported separately from investigation metrics. A detection win
never counts as investigation evidence.

## 8. Rule selection and repair (measured separately)

- **Rule selection**: `vygl-rules discover` against a labelled set of repositories. The label is which pack rules' frameworks are actually used. Reported as precision and recall of applicability.
- **Repair**: `vygl-rules validate-repair` over candidate repairs, with security correctness and behavioural regression reported **separately** (`verdict`: valid / insecure / regressed / insecure-and-regressed). Alert disappearance is reported and never used as the criterion.

## 9. What has been run, and what is pending

- Engineering: runner, scoring, replay and report are implemented and tested with the deterministic arm and scripted or authored providers (`tests/test_eval.py`). This demonstrates plumbing only.
- Development, deterministic arm only: `benchmark/eval/runs/2026-09-23-dev-deterministic/` (no model; see `benchmark/eval/README.md`).
- Live evaluation: **pending**. No provider credentials or paid budget are authorised for this work. The exact command and a resource estimate are in `benchmark/eval/README.md`.
- Held-out cases: **not yet collected**. The collection procedure and its constraints are in §2. Collection must finish, and its hashes must be committed, before any arm runs on them.

A generic benchmark win would not establish that automatic suppression is safe, which remains
out of scope.
