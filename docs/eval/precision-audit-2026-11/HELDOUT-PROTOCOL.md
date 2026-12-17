# Held-out evaluation protocol — DRAFT for review

Drafted 20 Nov 2026, **before** any held-out data has been selected, fetched or scanned,
and while the rule changes are still in progress. Nothing in it has been run.
Status: the owner's decisions of 20 Nov 2026 are recorded in section 7; the remaining
defaults stand unless changed before the dataset is drawn. From that point the protocol
is frozen, and deviations are recorded as deviations.

## 1. Question

Does the precision work on vygl-rules (0.4.1 → post-audit) improve precision, accuracy and
F1 on vulnerabilities and code the ruleset has never been tuned against, and how does the
result compare with Semgrep Community rules?

Every earlier number is development evidence: the 11 in-house repositories and the
401-CVE corpus were both read and used to change rules, in the earlier studies and again
in this audit.

## 2. Order of events (what makes it held-out)

1. Rule work finishes; the ruleset is committed. The commit hash is written here.
2. Only then is the dataset drawn, with a seed fixed in this document beforehand.
3. One scoring run per configuration. No rule is edited after the dataset is drawn.
   If any rule is changed in response to a held-out result, this dataset becomes a
   development set from that moment and is reported as such.
4. No agent or person who edits rules is given the dataset path.

Seed: `20261120`. Ruleset commit: `14fd961f0f1b752b6e42f0922b5f7ac6bb076a9d` (branch `precision-audit`, committed 22 Nov 2026 before the draw; pushed to GitHub the same day).

## 3. Dataset — three tiers, reported separately, never pooled

**H1 — fresh real CVEs (recall, discrimination, site-level precision).**
Source: the 16,406 OSV advisories with fix commits harvested on 8 Sep 2026
(`cvebench/candidates.jsonl`). Exclusions: the 401 development CVEs; **every repository
that appears in the development corpus** (repository-disjoint, not only CVE-disjoint);
advisories whose fix touches no file in a language the rulesets cover. Stratified by
language to the same usage weights as the development corpus, and by vulnerability class
so no class exceeds 20% of the sample, at most one CVE per repository.
The sampler produces one **ordered list of 300** eligible cases from the seed. The first
run uses the **first 64** of that list (owner's decision). Any later extension takes the
next cases in the same order, so the sample cannot be grown selectively, and results are
reported per stage (n=64, then cumulative).
Each case is scanned **before and after the maintainer's patch**: the vulnerable tree
gives TP/FN at the patched site, the fixed tree gives FP/TN at the same site. Eligibility and the
annotated site are decided from the fix commit by a labeller that sees neither tool's
output. Ground truth: the maintainer's fix, scorer v2 (`docs/eval/CVE-SCORING.md`).

**H2 — real application code with no known vulnerability at the scanned commit (noise).**
Open-source applications chosen by a fixed rule (for example the most-starred
repositories per language created after a cutoff, not in `vendor/noise`, not in H1, not
in the development corpus), about ten per language for the eight main languages.
Measures: findings per 1,000 lines, per rule and per tier; and precision on a stratified
random sample of findings adjudicated blind to which ruleset produced them.

**H3 — the frameworks the audit tier targets.**
Real Koa, Fastify, NestJS, Next, Mongoose and pg-promise applications. The framework gate
removes audit-tier findings from code that does not use those frameworks; H3 checks the
other half of the claim, that the gated rules still fire where the framework is present.

## 4. Configurations

| | Rules | Engine |
|---|---|---|
| A | vygl-rules 0.4.1 (`3c961c8`) | opengrep 1.25.0, production flags |
| B | vygl-rules post-audit (frozen commit) | same |
| C | semgrep-rules, pinned commit | semgrep, pinned version |
| C′ | semgrep-rules on the same engine as A/B where rules load | control for engine effects |

B is also reported with the audit tier excluded, so the tier's contribution and cost are
visible instead of averaged in.

## 5. Measures and tests

Primary: site-level precision, recall, F1 and accuracy on H1 (TP/FN on the vulnerable
site, FP/TN on its image in the fixed file), each with a Wilson 95% interval.
Paired comparisons (B vs A, B vs C) by exact McNemar on discordant cases.
Secondary: discrimination rate on H1; findings per 1,000 lines and adjudicated precision
on H2; retained detections on H3.

Stated in advance: a precision gain with a recall loss is reported as both numbers, not
summarised as an F1 gain alone; unresolved and partially scanned cases are counted and
shown, never dropped; if B does not beat A or C on a measure, that is the result.

## 6. Known limits, before the result

- H1 inherits the selection bias of public advisories with tidy fix commits.
- "No known vulnerability" in H2 is not "no vulnerability"; adjudicated precision there
  is a lower bound.
- The labeller for H1 eligibility and the H2 adjudicator are models unless a human takes
  the role; a model verdict will be labelled as one.
- Rules were tuned by engineers who knew the classes present in the development CVE
  corpus; repository-disjointness limits leakage but cannot remove class-level familiarity.

- With n=64 the first stage can only establish large differences. As a guide, a paired
  exact McNemar test needs roughly 10 or more discordant cases, nearly all in one
  direction, to reach p < 0.05. A smaller gap at n=64 is reported as "not distinguishable
  at this sample size", not as parity, and is the reason the ordered list runs to 300.

## 7. Decisions

Owner's decisions, 20 Nov 2026:

1. **H1 starts with 64 CVEs**, each scanned before and after the patch.
2. **Adjudication is done by the owner, with Claude assisting.** Verdicts are recorded as
   human verdicts with model assistance; where the model's suggestion and the owner's
   verdict differ, both are kept. The adjudicator is not blind to the project's aims,
   which is stated as a limit; findings are presented without the name of the ruleset
   that produced them.
3. **Semgrep baseline: the version in the existing documents**, semgrep-rules commit
   `b26496d72915` (the 23 Sep 2026 baseline), for comparability with the published numbers.

Owner's instructions, 21 Nov 2026: build "the best dataset possible with reasonable
diversification to show results clearly and honestly", and do not wait for further
approval before creating it. The dataset is therefore drawn as soon as the ruleset is
frozen, under the sampling design below.

### 7a. H1 sampling design (fixed 21 Nov 2026, before the draw; replaces the wording of section 3 where they differ)

Written while the sampler was tested on a throwaway seed (seed 1, output discarded); the
real seed has not been used. Sampler: `scripts/heldout_sample.py`.

- **Pool and exclusions.** Advisories with a CVE id and exactly one fix commit, minus
  every development CVE and every development repository, minus every repository touched
  by the Sep 2026 pilot (`cvebench/pilot.jsonl`, `results.jsonl`), on which both rulesets
  were already scanned. One advisory per repository. On the throwaway seed this leaves
  about 3,800 of 16,406.
- **No class filter at sampling time.** The development corpus was built by preferring
  classes the ruleset covers. H1 is not: advisories are drawn regardless of CWE, and a
  labeller who sees no scanner output decides from the fix diff whether the case is
  detectable in principle by a pattern or intrafile-taint tool, using the written
  criteria of `benchmark/groundtruth/cve/SCHEMA.md` (rule 3). Cases judged out of scope
  are kept in the record with the reason and reported as a share of real CVEs, but are
  not in the scored denominator. This is the same treatment as the development corpus
  (82 of 401) so the two are comparable.
- **Diversification.** Fixed quota per ecosystem for the first stage (sum 64): npm 12,
  PyPI 12, Maven 10, Go 10, Packagist 8, RubyGems 4, NuGet 4, crates.io 4. No
  vulnerability class may exceed 20% of a stage (13 of 64); the class is the labeller's.
  The quotas are a design choice, not the development corpus's weights: the pool has no
  C or C++ advisories (OSV package ecosystems only), which is a stated limit of H1.
- **Order instead of "a list of 300".** The sampler writes, per ecosystem, the complete
  seeded permutation of eligible advisories. Cases are labelled in rank order; the stage
  sample is the first cases per ecosystem that are (a) fetchable, (b) have a fix that
  touches source in a covered language, (c) in scope, and (d) under the class cap,
  evaluated in a fixed interleaved order by script. Every skipped rank is recorded with
  its reason. A later stage continues down the same lists with the same quotas.
- **What the labeller records** for an accepted case: vulnerable commit (first parent of
  the fix), files and line numbers as they exist at the vulnerable commit, class, CWE,
  the sink expression, and a one-line fix summary, in the development ground-truth
  format so the same scorer (v2) is used unchanged.

Freeze without a commit: the owner commits on request only, so the freeze is recorded as
the SHA-256 of a tar of `rules/` and the generator inputs, plus the saved diff against
`upstream-main`; the commit hash is added when the owner commits.


### 7b. Labelling: two independent labellers (added 22 Nov 2026, after the first labelling pass, before any scan of held-out code)

What was known when this was written: the first pass labelled 192 candidates (77 usable
and in scope, 85 usable and out of scope, 30 unusable). No scanner had been run on any
held-out file, and no result of either ruleset on this data existed. The reason for the
addition is in the first pass itself: 13 of the 77 in-scope labels were marked low
confidence by the labeller, and a few carry classes (`csrf`, `access-control`,
`race-condition`) that are normally out of scope.

- Every candidate is labelled a second time by a labeller who cannot see the first label.
- **Primary sample:** a case is scored only if both labellers accept it, both judge it in
  scope, and the second labeller annotates at least one line within 10 lines of a line
  annotated by the first in the same file. The scored site and class are the first
  labeller's.
- Disagreements are not resolved by a third model. They are listed for the owner, kept
  out of the primary denominator, and counted in the funnel. Agreement (raw and Cohen's
  kappa) on usable / in scope is reported.
- Quotas and the class cap apply to the primary sample; ranks are consumed in order as
  before, and more ranks are labelled only where a quota is not met.
- **Stated in advance about the scorer:** in 25 of the 77 first-pass in-scope cases the
  labeller recorded that the fix adds a check upstream and leaves the sink line unchanged.
  A tool that reports that line before and after the fix gets no credit under scorer v2,
  although an intrafile tool may be unable to see a sanitiser in another file. Results
  are therefore reported for all cases and separately for cases where the fix changes
  the annotated lines. This applies equally to every configuration.

### 7c. Extension to 256 cases, and one rule change tested on the new cases (22 Nov 2026)

Written after the stage-1 result was known (section 5c of the working log) and before
any candidate beyond stage 1 was labelled for this purpose, fetched as a tree or scanned.

- **Owner's decision, 22 Nov 2026:** grow H1 to 256 scored cases. This is stages 2 to 4
  of the same ordered lists, same quotas (four times the stage-1 numbers in total), same
  class cap (20%, 51 of 256), same double labelling and selection script
  (`heldout_accept.py --stage 4`). Reason: at n = 64 recall is known to about ±11 points
  and precision to about ±17; the comparison of credited detections cannot be resolved.
- **Stage 1 is spent for any new rule work.** Its results are known, and they motivate
  one change: the framework gate removed audit-tier detections at process-execution,
  code-evaluation and file sinks in library code. A repaired ruleset **B′** is to be made
  on a new branch from `14fd961`, using only stage-1 knowledge and the development
  corpora, and frozen (committed) **before** any stage 2–4 tree is scanned. Whoever edits
  rules is not given the stage 2–4 labels or trees.
- **What is scored, once, on stages 2–4 (192 cases):** A (0.4.1), B (`14fd961`), B′, each
  with and without the audit tier, and C, C′ (semgrep-rules `b26496d`).
- **How it is reported.** For A, B, C: stages 2–4 alone (192), and pooled with stage 1
  (256); the pooled figure is legitimate for these three because none of them changed
  after stage 1. For B′: stages 2–4 only; its stage-1 figures are in-sample and are
  labelled so. Primary comparisons, fixed now: A vs C and B′ vs C on detection and on
  credited detection (exact McNemar); B′ vs A and B′ vs B on the same. If B′ is not
  better than A on the 192, that is the result.
- NuGet has 38 candidates in all; if its quota of 16 cannot be met the shortfall is
  reported and not filled from another ecosystem.

### 7d. Scorer correction and outcome of the extension (22 Nov 2026)

- **Scorer correction, made after stage 1 was scored and before any stage 2–4 tree was
  scanned.** The scorer gave a TypeScript target only the `typescript/` rule directory;
  in production JavaScript rules also run on TypeScript files. Corrected for every
  ruleset (rules commit `bd06d67`). Because it follows a seen result, stage 1 is reported
  under both scorings; stages 2–4 only under the corrected one.
- **Deviation from 7c:** B′ contains one of the two planned repairs. The Ruby file-read
  companion was withdrawn before the freeze on development evidence (more findings on a
  library sample than 0.4.1, no separation of vulnerable from fixed code).
- **Sample reached:** 252 of 256; NuGet 12 of 16 (list exhausted).
- B′ frozen as `6d93193` before the stage 2–4 scan.

Defaults proposed and not yet changed by the owner:

4. At most one CVE per repository in H1.
5. H2 selection: the ten most-starred applications per language created after
   1 Jan 2025, for the eight main languages, excluding anything in `vendor/noise`, H1 or
   the development corpus.

### 7e. Who the labellers were (recorded 17 Dec 2026; nothing above is changed)

No person labelled any case. Both passes were run by AI agents on Claude models, which the
sections above call "a labeller". The model is recorded per agent in the session logs of
the labelling runs, which are not published; the label files themselves do not name it.

| Candidates | First labeller | Second labeller | Scored cases among them |
|---|---|---|---|
| 823 of 843 | Claude Mythos 5.2 (`claude-mythos-5-2`) | Claude Mythos 5.2 | 249 of 252 |
| 20 (RubyGems ranks 41–60, labelled 22 Nov 2026) | Claude Fable 5.2 (`claude-fable-5-2`) | Claude Fable 5.2 | 3 (CVE-2015-4412, CVE-2020-25739, CVE-2020-36599) |

Each case's two labels came from the same model, given the same written instructions, in
separate agents that could not read each other's labels. The agreement reported for
these labels (raw 0.943, Cohen's kappa 0.905 over all 843 candidates) therefore measures
how consistently one model applies the written rules, not agreement between independent
experts.
