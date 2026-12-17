# Precision audit, held-out test and verifier re-measurement — November 2026

This document continues [`RECALL-LOOP.md`](RECALL-LOOP.md) (see its §16 for the summary). It
records one study, run 19 Nov – 9 Dec 2026:

1. a precision audit of Vygl Sense (ruleset commit `14fd961`, branch `precision-audit`
   of the rules repository);
2. the first test of the ruleset, and of the audit, on CVEs that no rule work had seen:
   252 real CVEs drawn after the rules were frozen, against semgrep-rules;
3. a defect found in the CVE scorer during that test (TypeScript targets), its correction,
   and the corrected figures for the 401-CVE development corpus;
4. the LLM verifier re-measured on the held-out CVEs and on the development corpus, with two
   models (glm-5.3-flash and qwen3.8-27b);
5. the three rulesets on a fresh snapshot of 12 production codebases, with every finding
   passed through the verifier;
6. (added 24 Nov) GitLab's SAST rules as a fourth ruleset, and a stack-level comparison
   with Checkov;
7. (added 9 Dec) three independent runs of glm-5.3-flash on the same findings, and a second
   scorer correction found by a test written to stop the first from recurring.

Data and scripts: [`docs/eval/precision-audit-2026-11/`](../docs/eval/precision-audit-2026-11/) — the protocol as
written before the data was drawn (`HELDOUT-PROTOCOL.md`), the 252-case ground truth and
selection record (`heldout-h1/`), result tables (`step6_tables.json`,
`verifier_tables.json`, `production_summary.json`, and from 9 Dec
`verify_repeats_tables.json`, `closed_after_fix_runs.json` and `parity-2026-12-07/`) and the
scripts as run. Production
results are aggregates only. The interactive report is
[`artifacts/six-configurations.html`](artifacts/six-configurations.html), Part four.

> **Names.** The two editions of the ruleset compared here have product names. **Vygl Sense**
> is vygl-rules 0.4.1 (commit `3c961c8`), the high-sensitivity edition: its rules fire wherever
> a function parameter can reach a dangerous call. **Vygl Focus** is the ruleset after the
> November 2026 audit (commit `14fd961`), the low-noise edition: the same rules, firing only
> where the code shows the framework and the input are really there. Tables below use the
> names; data files, scripts, commit messages and the superseded appendix use "0.4.1" / "A" and
> "post-audit" / "B".
> Recommended use, on this evidence: Focus when no AI verifier is available (same held-out
> detection as Sense, 72 vs 75, at a fourteenth of the production alerts); Sense with an AI
> verifier when the verification budget allows (67 vs 60 detections with glm-5.3-flash,
> p = 0.12; no difference with qwen3.8-27b; fourteen times the verifier calls). Over three
> glm-5.3-flash runs Sense keeps 63–69 detections against 60–64 for Focus, with the same
> share closing after the fix; see "Three runs of the verifier".

**Headline.** On 252 CVEs that no rule work had seen, Vygl Sense detects 75, the
audited ruleset 72 and semgrep-rules 42, all at about 60% precision at the fixed site
(p < 0.0001 for either vygl ruleset against semgrep-rules). The audit made the ruleset
far quieter on application code and changed nothing measurable on held-out CVEs.


**Best recall and F1 on held-out data: Vygl Sense.** Of the three rulesets, 0.4.1
has the highest recall (31.8%) and the highest F1 (0.416) on the 252 held-out CVEs.
Against semgrep-rules (17.1%, 0.267) the lead is statistically established. Against the
audited ruleset (30.5%, 0.409) it is a point estimate only: 75 detections to 72, 5 cases
found only by 0.4.1 and 2 only by the audited ruleset (p = 0.45). The audited ruleset has
the higher precision (62.1% against 60.0%), accuracy and count of credited detections, by
margins that are equally indistinguishable; on the development corpus, where the audit
was tuned, the order is reversed (F1 0.556 against 0.510).

## Results: 252 held-out CVEs, corrected scorer (22 Nov 2026)

Run records: stage 1 rescored `out/final-tsfix/heldout-*`; stages 2–4
`out/final-h2/heldout2-*`; development rerun `out/final-tsfix/dev-cve-*`; tables by
`scripts/step6_tables.py` → `out/final-h2/step6_tables.json`. A = Vygl Sense (vygl-rules 0.4.1,
`3c961c8`), B = Vygl Focus (post-audit, `14fd961`), B′ = B plus the child_process alias binding
(`6d93193`), "−" = audit tier dropped, C = semgrep-rules `b26496d7` on semgrep 1.173.0,
C′ = the same on opengrep 1.25.0. Scorer v2 with the TypeScript correction of Step 5d.
"Credited" = detected and a detecting rule is quiet at the fixed site (or the site was
removed). Intervals are Wilson 95%; tests are exact McNemar on discordant cases.

**Held-out, pooled stages 1–4 (252 CVEs, 252 repositories) — the primary result**

| | TP | FP | FN | TN | precision | recall | F1 | accuracy | credited |
|---|--:|--:|--:|--:|---|---|--:|--:|--:|
| A Vygl Sense | 75 | 50 | 161 | 180 | 60.0% [51.2, 68.2] | 31.8% [26.2, 38.0] | 0.416 | 0.547 | 31 |
| A− | 59 | 39 | 177 | 191 | 60.2% | 25.0% | 0.353 | 0.536 | 26 |
| B Vygl Focus | 72 | 44 | 164 | 185 | 62.1% [53.0, 70.4] | 30.5% [25.0, 36.7] | 0.409 | 0.553 | 34 |
| B− | 59 | 37 | 177 | 192 | 61.5% | 25.0% | 0.355 | 0.540 | 27 |
| C Semgrep | 42 | 28 | 203 | 212 | 60.0% [48.3, 70.7] | 17.1% [12.9, 22.4] | 0.267 | 0.524 | 17 |
| C′ | 43 | 28 | 203 | 213 | 60.6% | 17.5% | 0.271 | 0.526 | 18 |

Detection could not be judged in 16 cases for A and B and 7 for C (partial scans).

| Pair | detected: only first / only second | p | credited: only first / only second | p |
|---|--:|--:|--:|--:|
| A vs C | 46 / 13 | 0.00002 | 19 / 5 | 0.0066 |
| B vs C | 42 / 12 | 0.00005 | 21 / 4 | 0.0009 |
| B vs A | 2 / 5 | 0.45 | 5 / 2 | 0.45 |
| B vs B− (audit tier) | 13 / 0 | 0.0002 | 7 / 0 | 0.016 |
| A vs A− (audit tier) | 16 / 0 | 0.00003 | 5 / 0 | 0.063 |
| C vs C′ (engine) | 0 / 1 | 1.0 | 0 / 1 | 1.0 |

**Stages 2–4 alone (188 CVEs; the only held-out data for B′)**

| | TP | FP | FN | TN | precision | recall | F1 | credited |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| A | 56 | 39 | 120 | 135 | 58.9% | 31.8% | 0.413 | 24 |
| B | 55 | 34 | 120 | 138 | 61.8% | 31.4% | 0.417 | 27 |
| B′ | 56 | 33 | 119 | 139 | 62.9% | 32.0% | 0.424 | 28 |
| C | 30 | 22 | 153 | 159 | 57.7% | 16.4% | 0.255 | 10 |

B′ vs B: 1 / 0 detected, 1 / 0 credited. B′ vs A: 3 / 3 detected, 5 / 1 credited
(p = 0.22). B′ vs C: 35 / 9 detected (p = 0.0001), 19 / 1 credited (p = 0.00004).

**Stage 1 rescored (64)**: A 19 TP / 11 FP, B 17 / 10, C 12 / 6. Under the first
scoring (Step 5c) these were 18 / 10, 13 / 8 and 9 / 4. B vs A is now 0 / 2 detected.

**Development CVE corpus rescored (319 eligible; in-sample)**: A 123 TP / 66 FP
(precision 65.1%, recall 42.0%, F1 0.510); B 132 / 46 (74.2%, 44.4%, 0.556); C 75 / 39
(65.8%, 23.8%, 0.350). B vs A credited 33 / 8, p = 0.0001.

**Where each ruleset detects, pooled 252** (n: A, B, C). By ecosystem: PyPI 48: 21, 21,
14; npm 48: 21, 18, 11; Maven 40: 14, 15, 5; Go 40: 11, 11, 3; Packagist 32: 4, 5, 6;
RubyGems 16: 2, 0, 1; crates.io 16: 1, 1, 1; NuGet 12: 1, 1, 1. By class: XSS 41: 7, 7,
**13**; path traversal 30: 11, 9, 1; command injection 23: 8, 7, 2; code injection 16:
8, 8, 7; SSRF 16: 4, 4, 1; zip-slip 9: 8, 8, 0; deserialization 9: 4, 5, 5.
Where the fix leaves the annotated line unchanged (94 cases): detected A 30, B 27, C 18;
credited 5, 5, 4. Where it changes it (158): detected 45, 45, 24; credited 26, 29, 13.

**Conclusions, replacing those of Step 5c where they differ**

1. **vygl-rules detects more real CVEs than semgrep-rules on held-out data, and the
   difference is established.** 75 (A) and 72 (B) against 42 of 252; p < 0.0001. It also
   holds on the stricter measure: 31 and 34 credited against 17, p = 0.007 and 0.001. It
   is not an engine effect (C′). Precision at the fixed site is the same for all three,
   60–62%, with overlapping intervals: vygl-rules buys the extra recall at no measured
   precision cost on this sample, and at more findings in absolute terms (50 and 44
   sites still flagged after the fix, against 28).
2. **The audit neither helped nor hurt on held-out CVEs.** B vs A: 72 vs 75 detected
   (2 / 5 discordant), 34 vs 31 credited, 44 vs 50 false positives; nothing
   distinguishable. Step 5c's "the audit lost five held-out detections and its gain does
   not transfer" was half artifact: three of the five were the TypeScript scoring defect
   (Step 5d). What remains true is that the large in-sample gain on the development
   CVE corpus (precision 65% → 74%, credited 33 / 8) does not appear on held-out data,
   where the same comparison gives 62% vs 60% and 5 / 2.
3. **The audit's supported benefit is noise on application code**: 5,029 → 435 findings
   on the in-house repositories at equal coverage of confirmed issues (in-sample), with
   held-out CVE detection unchanged. That is a different and more modest claim than a
   precision gain on CVEs, and it is the one the evidence supports.
4. **The audit tier earns its place.** Removing it costs 16 held-out detections in A and
   13 in B and no rule outside it makes them up (p ≤ 0.0002); it adds 11 and 7 false
   positives at the fixed site.
5. **B′ is a no-op at this scale**: one more detection than B on 188 cases.
6. **Semgrep's rules are better at XSS** (13 of 41 against 7) and no worse on PHP;
   vygl-rules leads on path traversal, command injection, zip-slip and SSRF, and in
   Python, JavaScript/TypeScript, Java and Go. Neither detects much in Ruby, Rust or C#.
7. **Absolute recall is low for all**: 32% of in-scope held-out CVEs for vygl-rules, 17%
   for semgrep-rules, and 319 of the 608 usable CVEs examined (52%) were judged outside
   what a pattern or intrafile tool can see at all.

**Limits specific to this step.** The harness correction was made after seeing stage-1
results; it was applied to all rulesets and fixed before stages 2–4 were scanned, so the
188-case figures are free of that objection and they agree with the pooled ones. Ground
truth is by two model labellers (kappa 0.91), not human experts; 37 disagreement cases
are excluded and listed. NuGet has 12 cases, not 16. No C or C++.

## The LLM verifier on the CVE benchmark, two models (23 Nov 2026)

Run records: `out/cve-verify/` (glm-5.3-flash), `out/cve-verify-qwen/` (qwen3.8-27b);
pipeline `scripts/cve_verify_v2.py`, runners `scripts/run_cve_verify.sh`,
`scripts/run_qwen_verify.sh`; consolidated in `out/cve-verify/verifier_tables.json`.

**Method.** For each ruleset the findings that can decide a case's site-level outcome
are extracted from the scorer's evidence: right-family findings at the annotated lines
of the vulnerable file, and right-family findings in the fixed file. Each needed file is
rescanned with exactly the rules concerned, to recover the full engine result (message,
data-flow trace) that the production verifier receives; 99.6% of findings were recovered
that way, the rest are sent without a trace. Each finding goes to the Vygl verifier
(e2e-harness, production system prompt and parser, temperature 0.1). The benchmark is
then re-scored with the scorer's own `decide()` after removing rejected findings.
Before any verdict was used, the pipeline was checked to reproduce the unverified
held-out matrix exactly (75/50/161/180, 72/44/164/185, 42/28/203/212).

Policies: **production** — a finding is dropped only on a `false_positive` verdict
(`uncertain` and errors are kept); **strict** — kept only on `true_positive`.

Models, and what had to be changed to make them answer:
- **glm-5.3-flash** (Z.ai API): with its default thinking mode it spends the whole
  completion on reasoning and returns no answer (1 verdict per minute, all time-outs).
  Run with the harness's `VYGL_AI_DISABLE_THINKING=1`, as in the Sep 2026 census.
- **qwen3.8-27b** (NVFP4 quantisation by Unsloth, self-hosted): same failure on real
  prompts (1,024 reasoning tokens, no content). `reasoning_effort: "none"` is the only
  switch that works on this server; added to the request body by `scripts/verify_wrap.py`
  without modifying the harness.
In both cases the request body is therefore not byte-identical to the platform's.

**Held-out, 252 CVEs** (TP / FP at the fixed site; "credited" = detected and quiet after
the fix)

| Ruleset | Verifier | TP | FP | precision | recall | F1 | credited |
|---|---|--:|--:|--:|--:|--:|--:|
| Vygl Sense | none | 75 | 50 | 60.0% | 31.8% | 0.416 | 31 |
| | glm-5.3-flash, production | 67 | 27 | 71.3% | 28.5% | 0.407 | 47 |
| | glm-5.3-flash, strict | 55 | 19 | 74.3% | 23.4% | 0.356 | 43 |
| | qwen3.8-27b, production | 57 | 26 | 68.7% | 24.4% | 0.360 | 37 |
| | qwen3.8-27b, strict | 54 | 24 | 69.2% | 23.1% | 0.346 | 36 |
| Vygl Focus | none | 72 | 44 | 62.1% | 30.5% | 0.409 | 34 |
| | glm-5.3-flash, production | 60 | 25 | 70.6% | 25.5% | 0.375 | 41 |
| | glm-5.3-flash, strict | 57 | 20 | 74.0% | 24.3% | 0.365 | 41 |
| | qwen3.8-27b, production | 57 | 23 | 71.2% | 24.3% | 0.362 | 35 |
| | qwen3.8-27b, strict | 55 | 22 | 71.4% | 23.4% | 0.353 | 35 |
| semgrep-rules | none | 42 | 28 | 60.0% | 17.1% | 0.267 | 17 |
| | glm-5.3-flash, production | 34 | 14 | 70.8% | 13.9% | 0.232 | 22 |
| | glm-5.3-flash, strict | 29 | 10 | 74.4% | 11.9% | 0.205 | 21 |
| | qwen3.8-27b, production | 33 | 15 | 68.8% | 13.5% | 0.225 | 20 |
| | qwen3.8-27b, strict | 32 | 15 | 68.1% | 13.1% | 0.219 | 19 |

**Development corpus, 319 eligible CVEs (in-sample)**, production policy

| Ruleset | none | glm-5.3-flash | qwen3.8-27b |
|---|---|---|---|
| Vygl Sense | 123 TP / 66 FP, P 65.1%, F1 0.510 | 96 / 24, P 80.0%, F1 0.471 | 95 / 26, P 78.5%, F1 0.465 |
| Vygl Focus | 132 / 46, P 74.2%, F1 0.556 | 103 / 17, P 85.8%, F1 0.499 | 99 / 17, P 85.3%, F1 0.483 |
| semgrep-rules | 75 / 39, P 65.8%, F1 0.350 | 50 / 13, P 79.4%, F1 0.267 | 51 / 17, P 75.0%, F1 0.268 |

**Findings**

1. **The verifier raises precision and lowers recall, and F1 does not improve, for
   every ruleset, both models and both corpora.** On held-out data precision goes from
   about 60% to about 70% and the findings left on fixed code roughly halve; 8 to 18 real
   detections are discarded. This repeats on unseen CVEs, with a second model, what
   the Sep 2026 study found on the development corpus.
2. **The verifier does remove what it is for.** On fixed code it rejects about two
   thirds of the right-family findings (glm: 510 of 859 for 0.4.1). The count of clean
   detections (caught, and quiet after the fix) rises: 31 → 47 for 0.4.1 with glm.
3. **The cost is on the vulnerable side.** It also rejects 29% of the findings that sit
   on a known vulnerable line (glm, 0.4.1: 95 of 326 rejected, 49 uncertain). A verifier
   that sees one file and ±10 lines cannot confirm reachability, and it says no.
4. **Best combination on held-out data: 0.4.1 with glm-5.3-flash under the production
   policy** — 67 detections, 47 clean, F1 0.407 against 0.416 unverified. The strict
   policy costs a further 12 detections for 3 points of precision.
5. **The two models are close in aggregate and disagree on one finding in five.** Same
   keep-or-drop decision on 80% to 85% of held-out findings (76% to 80% on the
   development corpus). qwen3.8-27b is more decisive (far fewer `uncertain`) and is
   harsher on 0.4.1's detections (57 kept against 67).
6. **vygl-rules stays ahead of semgrep-rules with the verifier on**: 67 and 60 detections
   against 34 (glm), 57 and 57 against 33 (qwen), at equal precision.

Limits: one run per model at temperature 0.1, and a spot check gave opposite verdicts
for the same finding on two consecutive qwen calls, so single-run figures carry
run-to-run noise that was not measured. The verifier judges findings one at a time;
the scorer's fixed-site column only counts right-family findings.

## Production codebases: volume and verified findings (23 Nov 2026)

A fresh shallow snapshot of 12 production codebases taken on 22 Nov 2026 (eight of them
at commits from November): 9,232 source files, 1.69 million lines, in Go, Python,
TypeScript and JavaScript. Not the Aug 2026 copies that the audit was tuned on, though
the same projects, so this is new code from the same organisation, not independent data.
Scans: Vygl Sense and post-audit (`14fd961`) on opengrep 1.25.0 with production
flags; semgrep-rules `b26496d` on semgrep 1.173.0, security category only. One vendored
886 KB JavaScript documentation bundle was removed from one codebase for all three
rulesets: with it the production scan did not finish that codebase in 76 minutes (twice).
Every finding was sent to the verifier. There is no human ground truth here: "confirmed"
below means the model returned `true_positive`.

| | Vygl Sense | Vygl Focus | semgrep-rules |
|---|--:|--:|--:|
| Findings | 12,491 | 897 | 460 |
| per 1,000 lines | 7.4 | 0.53 | 0.27 |
| Distinct sites (file, line) | 7,127 | 755 | 411 |
| Rules that fired | 212 | 102 | 59 |
| glm-5.3-flash: rejected | 12,168 | 675 | 400 |
| glm-5.3-flash: left to triage (not rejected) | 323 | 222 | 60 |
| glm-5.3-flash: confirmed findings / distinct sites | 112 / 83 | 106 / 72 | 32 / 31 |
| glm-5.3-flash: confirmed share of findings | 0.9% | 11.8% | 7.0% |
| qwen3.8-27b: left to triage | 270 | 208 | 66 |
| qwen3.8-27b: confirmed findings / distinct sites | 232 / 175 | 189 / 137 | 65 / 59 |
| qwen3.8-27b: confirmed share of findings | 1.9% | 21.1% | 14.1% |

1. **The audit's effect holds on current production code**: 93% fewer findings than
   0.4.1 (12,491 → 897). 11,007 of 0.4.1's findings are from the audit tier; post-audit
   that tier produces 99.
2. **Almost nothing verifier-confirmed is lost by the audit**: of the 83 sites glm
   confirms for 0.4.1, 71 are also reported by Vygl Focus, which has 72
   confirmed sites of its own. By qwen3.8-27b's verdicts less is kept: 135 of the 175
   sites it confirms for 0.4.1 are also reported post-audit. The two models agree on 98%
   of keep-or-drop calls over the 12,491 findings, nearly all of which both reject.
3. **Against semgrep-rules: about twice the volume and two to three times the confirmed
   findings.** Vygl Focus yields 72 confirmed sites to semgrep-rules' 31 by
   glm, 137 to 59 by qwen, with a higher confirmed share (11.8% vs 7.0%; 21.1% vs 14.1%).
   0.4.1 reaches the same confirmed sites only through 12,491 findings.
4. **The two rulesets find different things.** Only 3 of semgrep-rules' 31 confirmed
   sites are also flagged by vygl-rules, and 14 of vygl-rules' 72 by semgrep-rules.
   vygl-rules' confirmed findings are mostly tokens kept in browser storage (CWE-922, 33),
   path traversal (17), information exposure (13), XSS (9), SQL injection (6);
   semgrep-rules' are mostly CSV injection (CWE-1236, 14) and weak password requirements
   (5). Running both covers more than either.
5. **The models agree on volume, not on confirmation.** They make the same keep-or-drop
   call on 84% (vygl) and 89% (semgrep) of findings, but qwen confirms nearly twice as
   many as glm, which marks 115 of the 897 as `uncertain`. The ranking of the rulesets
   is the same under both.

What this is not: a precision measurement. A model's `true_positive` on one file with
no deployment context is a triage signal; the Sep 2026 study found that verdicts on
in-house code transfer imperfectly to human adjudication. The comparison between
rulesets under the same judge is the supportable part.

## A fourth ruleset: GitLab SAST rules (24 Nov 2026)

GitLab's `sast-rules` repository (the rules of GitLab's Semgrep-based SAST analyzer) at
commit `83144bd` of 17 Nov 2026: 593 rules for C/C++, C#, Go, Java, JavaScript, Kotlin,
PHP, Python, Ruby, Scala and Swift. Scored with the same scorer, options and cases on
semgrep 1.173.0 (`scripts/score_side.py`, `scripts/run_gitlab.sh`,
`scripts/gitlab_tables.py`; run records `out/gitlab/`). JavaScript rules run on
TypeScript targets, as for the other rulesets. The repository's QA-fixture copies of
rules (11 files) are not part of the ruleset and were left out; every language pack
validates on the engine version used and no rule was excluded.

A first run is discarded and not reported: it included the QA-fixture copies, one of
which does not parse and made every PHP scan fail, and it gave TypeScript targets no
rules. It showed 21 detections with 63 cases undecidable.

**Held-out, 252 CVEs**

| | TP | FP | precision | recall | F1 | credited | undecidable |
|---|--:|--:|--:|--:|--:|--:|--:|
| Vygl Sense | 75 | 50 | 60.0% | 31.8% | 0.416 | 31 | 16 |
| Vygl Focus | 72 | 44 | 62.1% | 30.5% | 0.409 | 34 | 16 |
| semgrep-rules | 42 | 28 | 60.0% | 17.1% | 0.267 | 17 | 7 |
| GitLab SAST rules | 22 | 15 | 59.5% | 9.1% | 0.158 | 9 | 10 |

Paired, detected (first only / second only): 0.4.1 vs GitLab 54 / 1; post-audit vs
GitLab 51 / 1; semgrep-rules vs GitLab 25 / 5 (p = 0.0003). Credited: 24 / 2, 27 / 2,
9 / 1 (p = 0.02). Of GitLab's 22 detections, 21 are also made by Vygl Focus
and 17 by semgrep-rules; one CVE is detected by GitLab's rules alone. By class GitLab's
rules detect 7 of 16 code-injection and 3 of 9 deserialization cases and none of the 41
XSS, 30 path-traversal, 16 SSRF, 12 ReDoS or 10 SQL-injection cases.

**Development corpus, 319 eligible (in-sample for vygl-rules, not for the others)**

| | TP | FP | precision | recall | F1 | credited |
|---|--:|--:|--:|--:|--:|--:|
| Vygl Sense | 123 | 66 | 65.1% | 42.0% | 0.510 | 70 |
| Vygl Focus | 132 | 46 | 74.2% | 44.4% | 0.556 | 95 |
| semgrep-rules | 75 | 39 | 65.8% | 23.8% | 0.350 | 42 |
| GitLab SAST rules | 64 | 29 | 68.8% | 20.5% | 0.316 | 39 |

Here GitLab's rules are not distinguishable from semgrep-rules (29 / 18 discordant,
p = 0.14), while on held-out CVEs they detect about half as many. The development
corpus was built by preferring classic classes (command injection, deserialization,
XXE, code injection), which is where GitLab's rules have coverage; the held-out sample
was drawn without regard to class.

**Production, 12 codebases, 1.69 M lines**: 453 findings (0.27 per 1,000 lines) from 28
rules, against 460 for semgrep-rules (59 rules), 897 for Vygl Focus and 12,491
for 0.4.1. Verifier results follow.

**The verifier on GitLab's findings** (production policy; added when the runs finished)

| | no verifier | glm-5.3-flash | qwen3.8-27b |
|---|---|---|---|
| Held-out, 252 CVEs | 22 / 15, P 59.5%, F1 0.158 | 18 / 7, P 72.0%, F1 0.135 | 16 / 6, P 72.7%, F1 0.122 |
| Development corpus | 64 / 29, P 68.8%, F1 0.316 | 51 / 10, P 83.6%, F1 0.273 | 54 / 12, P 81.8%, F1 0.286 |

Same pattern as for the other rulesets: precision up, detections down
(22 → 18 and 16 on held-out), F1 lower.

Production, 453 findings: glm-5.3-flash rejects 420, leaves 33 to triage and
confirms 15 (15 distinct sites, 3.3% of findings); qwen3.8-27b rejects
422, leaves 31 and confirms 27 (27 sites, 6.0%).
For comparison glm-confirmed sites are 83 (0.4.1), 72 (post-audit), 31 (semgrep-rules).
9 of GitLab's 15 glm-confirmed sites are also flagged by Vygl Focus.


**Reading it**

1. The ordering on unseen CVEs is vygl-rules, then semgrep-rules, then GitLab's rules,
   with each step statistically clear on detection.
2. GitLab's rules are mostly sink-presence rules: they flag a dangerous call where it
   appears and rarely follow input to it, which fits their class profile.
3. **vygl-rules is not independent of this ruleset**: 214 of its rules are vendored from
   the same GitLab repository (`ATTRIBUTION.yaml`). The near-total containment of
   GitLab's detections in vygl's is partly by construction.
4. CWE mapping: 7 held-out cases have a GitLab finding on the vulnerable line that is
   not credited because its CWE tag is in another family; about 4 are arguably the right
   weakness (for example an exec rule tagged CWE-78 on a CWE-94 case). Crediting them
   gives about 26 and leaves the ordering unchanged. The same check for semgrep-rules
   (by an independent reviewer) found about 3.
5. Versions differ: GitLab's rules are of Nov 2026, semgrep-rules of June 2026.

## Share of caught CVEs whose finding closes after the fix, all settings (24 Nov 2026)

For each ruleset and verifier setting (production policy): of the CVEs caught, the share
where no detecting rule still fires at the site after the maintainer's fix. Closed % =
closed / (closed + still fires); caught cases where the fixed site could not be judged or
the file was deleted are left out. Data: `closed_after_fix.json`.

**Held-out, 252 CVEs**

| Ruleset | Verifier | caught | closed after the fix | still fires | closed % [95% CI] |
|---|---|--:|--:|--:|---|
| GitLab SAST rules | qwen3.8-27b | 16 | 12 | 2 | 85.7% [60, 96] |
| Vygl Sense | glm-5.3-flash | 67 | 45 | 10 | 81.8% [70, 90] |
| Vygl Focus | glm-5.3-flash | 60 | 39 | 12 | 76.5% [63, 86] |
| GitLab SAST rules | glm-5.3-flash | 18 | 13 | 4 | 76.5% [53, 90] |
| Vygl Sense | qwen3.8-27b | 57 | 35 | 12 | 74.5% [60, 85] |
| Vygl Focus | qwen3.8-27b | 57 | 33 | 12 | 73.3% [59, 84] |
| Semgrep rules | glm-5.3-flash | 34 | 21 | 9 | 70.0% [52, 83] |
| Semgrep rules | qwen3.8-27b | 33 | 19 | 9 | 67.9% [49, 82] |
| Vygl Focus | none | 72 | 32 | 26 | 55.2% [42, 67] |
| Vygl Sense | none | 75 | 29 | 32 | 47.5% [36, 60] |
| Semgrep rules | none | 42 | 16 | 19 | 45.7% [30, 62] |
| GitLab SAST rules | none | 22 | 9 | 11 | 45.0% [26, 66] |

**Development corpus, 319 eligible (in-sample for vygl-rules)**

| Ruleset | Verifier | caught | closed after the fix | still fires | closed % [95% CI] |
|---|---|--:|--:|--:|---|
| Vygl Focus | glm-5.3-flash | 103 | 81 | 4 | 95.3% [89, 98] |
| Vygl Sense | glm-5.3-flash | 96 | 78 | 5 | 94.0% [87, 97] |
| Vygl Focus | qwen3.8-27b | 99 | 78 | 5 | 94.0% [87, 97] |
| Vygl Sense | qwen3.8-27b | 95 | 77 | 7 | 91.7% [84, 96] |
| Semgrep rules | glm-5.3-flash | 50 | 43 | 4 | 91.5% [80, 97] |
| GitLab SAST rules | glm-5.3-flash | 51 | 41 | 4 | 91.1% [79, 96] |
| GitLab SAST rules | qwen3.8-27b | 54 | 41 | 5 | 89.1% [77, 95] |
| Vygl Focus | none | 132 | 95 | 15 | 86.4% [79, 92] |
| Semgrep rules | qwen3.8-27b | 51 | 40 | 7 | 85.1% [72, 93] |
| GitLab SAST rules | none | 64 | 39 | 16 | 70.9% [58, 81] |
| Vygl Sense | none | 123 | 70 | 33 | 68.0% [58, 76] |
| Semgrep rules | none | 75 | 42 | 23 | 64.6% [52, 75] |

- Without a verifier about half of the caught CVEs close on held-out data (45–55%); the
  post-audit ruleset is the best unverified setting.
- The verifier is what moves this measure: every ruleset reaches roughly 68–86% with either
  model.
- Best setting with a meaningful count: Vygl Sense with glm-5.3-flash, 81.8% (45 of
  55), which is also the largest number of closed findings. *(9 Dec: this is a single-run
  maximum. Over three runs the same setting gives 71.9–81.8%, mean 76.6%, against
  72.5–76.5% for Focus with the same model; it is not a distinct finding. See "Three runs
  of the verifier".)* GitLab's rules with
  qwen3.8-27b show 85.7% on 14 decidable cases (12 closed).
- The intervals of the eight verified settings overlap; the order among them is indicative.
- A finding that still fires is not always wrong: in 94 of the 252 cases the fix leaves the
  vulnerable line unchanged.

## The stack: Vygl Focus + Checkov against Semgrep's full security ruleset (24 Nov 2026)

vygl-rules covers application code only, by design: infrastructure-as-code is left to
Checkov, which ships with it as the other half of the stack. Every comparison above is
application rules against application rules (for semgrep-rules: the language directories,
`category: security`). That scope was not stated as a design choice in the first write-up,
and the production comparison left out both Checkov and semgrep-rules' own
infrastructure, configuration and generic rules. This section adds them.

Run: `scripts/run_stack_scans.sh` → `out/prod-stack/`. Checkov 3.3.11 (`--skip-path vendor`,
as in the Sep 2026 study); semgrep-rules `b26496d`, directories `dockerfile`, `terraform`,
`yaml`, `generic`, `json`, `bash`, `html`, security category, on semgrep 1.173.0.

**Production snapshot, 12 codebases — findings raised**

| | application code | infrastructure, config, secrets | total |
|---|--:|--:|--:|
| Vygl stack: Vygl Focus + Checkov | 897 | 471 | 1,368 |
| Vygl stack with Vygl Sense | 12,491 | 471 | 12,962 |
| Semgrep, full security ruleset | 460 | 860 | 1,320 |

Checkov's 471: Kubernetes, Helm and Kustomize 328, Dockerfile 51, Terraform 49, secrets
39, OpenAPI 4 (74 distinct checks, 102 files). semgrep-rules' 860: generic (mostly secret
patterns) 404, JSON 235, HTML 159, Terraform 30, YAML 22, Dockerfile 10 (38 rules, 193
files). The two cover different files: 21 files are flagged by both, 81 only by Checkov,
172 only by semgrep-rules. So with the stack counted, the two sides raise about the same
number of findings on this code (1,368 and 1,320); the "twice the alerts" of the
application-only comparison does not carry over.

**Known issues, Aug 2026 corpus (11 repositories, 40 hand-confirmed issues; in-sample)**

| | issues with a finding within 6 lines |
|---|--:|
| Vygl Focus alone | 18 of 40 |
| Checkov alone | 17 of 40 |
| **Vygl Focus + Checkov** | **35 of 40** |
| Vygl Sense + Checkov | 35 of 40 |
| Semgrep, all rules (Aug 2026 scan, semgrep-rules `40b8c63`) | 21 of 40 |

This reproduces, for the audited ruleset and with a simpler matching rule, the Sep 2026
result (vygl-rules + Checkov 35 of 44 against Semgrep 24 of 44, class-aware matching). The
two halves are complementary: Focus and Checkov each find about half of the issues and
almost none in common; 11 of the 40 issues are in Dockerfiles alone.

Limits: the 40 issues are those some tool flagged and a person confirmed, on the corpus
the rules were tuned on; the matching here is by proximity, not by weakness class; the
Semgrep figure uses the Aug 2026 scan and an older rules commit; no finding in the
infrastructure comparison on the new snapshot has been adjudicated or sent to the
verifier. Licences as recorded in this project: vygl-rules is released under MIT (since 17 Dec 2026);
Checkov and the engines carry their own open-source licences, which should be confirmed
before the stack is described by a single licence name.

## Three runs of the verifier (glm-5.3-flash, 9 Dec 2026)

Every verifier figure above comes from one run. To measure how much a verdict depends on the
run, glm-5.3-flash was run twice more on exactly the same findings: on the CVE corpora the
decision-relevant findings of the 22 Nov scoring, in production every finding. Same prompt,
same harness and settings as run 1 (thinking disabled, concurrency 8), and a fresh verdict
cache for each run, so no verdict is reused between runs. Policy: production (`drop_fp`).
Runs 2 and 3 of qwen3.8-27b were started and then paused at the owner's request (shared GPU
capacity); they are not reported. Two further models were run three times each instead (next
section). Data: `verify_repeats_tables.json`,
`closed_after_fix_runs.json`; scripts: `run_verify_repeats.sh`, `verify_repeats_tables.py`.

**Held-out, 252 CVEs** (values per run, run 1 first; closed % as in the previous section)

| Ruleset | TP, no verifier | TP | FP | precision | F1 | credited | closed %: mean (range) | same keep/drop in all 3 runs |
|---|--:|---|---|---|---|---|---|--:|
| Vygl Sense | 75 | 67, 63, 69 | 27, 29, 30 | 68.5–71.3% | 0.385–0.413 | 47, 40, 43 | 76.6 (71.9–81.8) | 79.5% |
| Vygl Focus | 72 | 60, 61, 64 | 25, 28, 25 | 68.5–71.9% | 0.375–0.395 | 41, 39, 43 | 75.0 (72.5–76.5) | 86.3% |
| semgrep-rules | 42 | 34, 31, 34 | 14, 16, 14 | 66.0–70.8% | 0.213–0.233 | 22, 18, 21 | 66.6 (63.0–70.0) | 76.4% |
| GitLab SAST rules | 22 | 18, 17, 17 | 7, 5, 4 | 72.0–81.0% | 0.129–0.135 | 13, 14, 14 | 83.8 (76.5–87.5) | 73.3% |

**Development corpus, 319 eligible** (in-sample for vygl-rules)

| Ruleset | TP, no verifier | TP | FP | precision | F1 | credited | closed %: mean (range) | same keep/drop in all 3 runs |
|---|--:|---|---|---|---|---|---|--:|
| Vygl Sense | 123 | 96, 93, 95 | 24, 29, 25 | 76.2–80.0% | 0.454–0.471 | 78, 72, 77 | 91.2 (88.9–94.0) | 78.6% |
| Vygl Focus | 132 | 103, 103, 101 | 17, 18, 15 | 85.1–87.1% | 0.494–0.499 | 81, 82, 81 | 95.3 (94.3–96.4) | 83.5% |
| semgrep-rules | 75 | 50, 52, 50 | 13, 13, 13 | 79.4–80.0% | 0.267–0.277 | 43, 46, 42 | 90.3 (87.5–92.0) | 81.3% |
| GitLab SAST rules | 64 | 51, 49, 49 | 10, 8, 10 | 83.1–86.0% | 0.265–0.273 | 41, 41, 37 | 92.2 (90.2–95.3) | 77.4% |

**Production, 12 codebases**

| Ruleset | findings | left to triage (kept) | confirmed sites | same keep/drop in all runs |
|---|--:|---|---|--:|
| Vygl Sense | 12,491 | 323, 315, 318 | 83, 94, 77 | 97.4% |
| Vygl Focus | 897 | 222, 226, 199 | 72, 79, 82 | 81.8% |
| semgrep-rules | 460 | 60, 70, 63 | 31, 36, 32 | 89.8% |
| GitLab SAST rules | 453 | 33, 33, 34 | 15, 17, 14 | 93.8% |

What holds in every run:

- The verifier raises precision and lowers F1 for every ruleset, on both corpora.
- With the verifier on, both vygl editions stay ahead of semgrep-rules and GitLab's rules on
  held-out detections (60–69 against 31–34 and 17–18) and on confirmed production sites
  (72–94 against 31–36 and 14–17).
- Vygl Sense keeps more held-out detections than Vygl Focus within each run (67/60, 63/61,
  69/64). The margin is of the same size as the run-to-run spread (Sense's lowest run, 63, is
  below Focus's highest, 64).

What does not hold:

- The share of caught CVEs that close after the fix is not distinguishable between Sense and
  Focus with the verifier (71.9–81.8% against 72.5–76.5%). The single-run "best setting" of
  the previous section is withdrawn as a distinct finding.
- On production code Vygl Sense confirms more sites than Vygl Focus in two runs (83/72,
  94/79) and fewer in the third (77/82); the production difference between the editions is
  within run-to-run variation.
- On the development corpus Sense's closed share ranged 88.9–94.0% and semgrep-rules'
  87.5–92.0%: orderings among verified settings that differ by a few points are not
  interpretable from one run.

Agreement: across the three runs the verifier gives the same keep-or-drop decision on 73–86%
of held-out findings and 77–84% of development findings, so roughly one finding in five is
decided differently in at least one run; the identical verdict (counting "uncertain") repeats
on 68–78% of held-out findings. In production, agreement is highest for Vygl Sense (97.4%):
most of its 12,491 findings are dropped in every run (315–323 are kept).

Consequence for method: from here on, verifier results are reported as the mean and range
of three runs, and a difference between verified settings is reported only if it exceeds
the run-to-run range.

Status: the CVE figures in this section use the findings of the 22 Nov scoring. They are
being rescored with the corrected scorer of the next section, and the three verifier runs
will be repeated on the rescored findings once the parity gate passes
(`glm_cve_v3.sh`); both versions will be kept.

## Two more verifier models, three runs each (qwen4-35b-a3b, DeepSeek V4.1 Flash 1017; 9–10 Dec 2026)

To see whether the three-run picture is specific to glm-5.3-flash, two more models are run
three times each on exactly the same alerts as the glm-5.3-flash runs (the 22 Nov findings and
the production scans; 20,008 alerts per run): qwen4-35b-a3b, then DeepSeek V4.1 Flash 1017.
The protocol was written to the working log before any verdict was read.

- Same production prompt, system prompt, temperature (0.1) and `response_format`; reasoning
  switched off (`reasoning: {enabled: false}`), as for the other models.
- Called through OpenRouter, each model pinned to one upstream deployment
  (`provider.order`, `allow_fallbacks: false`, `require_parameters: true`), so every call of
  every run reaches the same deployment and run-to-run differences are the model's, not the
  router's. qwen4-35b-a3b → Alibaba (precision not disclosed). DeepSeek V4.1 Flash 1017 →
  DeepInfra fp8: DeepSeek's own endpoint is excluded by the account's privacy setting (that
  provider may train on paid traffic), which is kept because production alerts carry
  in-house code.
- The three runs of a model run side by side, each its own process with its own in-run cache.
- `verify_wrap.py` logs each call's upstream, model and token usage; before any result is
  read, `check_openrouter_runs.py` requires complete, error-free verdict files, every call from
  the pinned upstream and no reasoning tokens. qwen4-35b-a3b: 60,031 calls, all from Alibaba,
  0 reasoning tokens, no failed verdict, $8.03 for three runs. DeepSeek V4.1 Flash 1017: 60,048
  calls, all from DeepInfra, likewise clean, $7.77 (not counting a stopped attempt, below).

Data: `verify_repeats_tables.json` (models `qwen4-35b-a3b`, `deepseek-v4.1-flash-1017`),
`closed_after_fix_runs.qwen4-35b-a3b.json`, `closed_after_fix_runs.deepseek-v4.1-flash-1017.json`;
scripts: `run_openrouter_verify.sh`, `resume_openrouter_when_funded.sh`, `verify_wrap.py`,
`check_openrouter_runs.py`, `closed_after_fix_runs.py`, `verify_repeats_tables.py`; the tables
below are printed by `md_verifier_model_tables.py`.

### qwen4-35b-a3b

**Held-out, 252 CVEs** (values per run, run 1 first)

| Ruleset | TP, no verifier | TP | FP | precision | F1 | credited | closed %: mean (range) | same keep/drop in all 3 runs |
|---|--:|---|---|---|---|---|---|--:|
| Vygl Sense | 75 | 67, 66, 64 | 33, 35, 34 | 65.3–67.0% | 0.386–0.400 | 40, 41, 41 | 73.0 (70.4–75.0) | 95.1% |
| Vygl Focus | 72 | 64, 65, 64 | 30, 30, 31 | 67.4–68.4% | 0.388–0.394 | 42, 43, 42 | 77.1 (76.9–77.4) | 95.3% |
| semgrep-rules | 42 | 40, 36, 37 | 18, 17, 20 | 64.9–69.0% | 0.242–0.264 | 23, 21, 19 | 63.2 (58.1–66.7) | 92.8% |
| GitLab SAST rules | 22 | 18, 19, 20 | 8, 7, 6 | 69.2–76.9% | 0.135–0.150 | 13, 13, 15 | 80.3 (76.5–83.3) | 88.7% |

**Development corpus, 319 eligible** (in-sample for vygl-rules)

| Ruleset | TP, no verifier | TP | FP | precision | F1 | credited | closed %: mean (range) | same keep/drop in all 3 runs |
|---|--:|---|---|---|---|---|---|--:|
| Vygl Sense | 123 | 104, 105, 103 | 34, 36, 33 | 74.5–75.7% | 0.485–0.488 | 79, 81, 80 | 87.9 (87.1–88.9) | 92.2% |
| Vygl Focus | 132 | 116, 116, 115 | 24, 24, 24 | 82.7–82.9% | 0.531–0.535 | 89, 90, 89 | 93.7 (93.7–93.8) | 93.3% |
| semgrep-rules | 75 | 59, 60, 60 | 20, 21, 21 | 74.1–74.7% | 0.302–0.305 | 41, 42, 42 | 80.1 (79.2–80.8) | 91.1% |
| GitLab SAST rules | 64 | 59, 59, 60 | 19, 19, 19 | 75.6–75.9% | 0.303–0.307 | 43, 43, 44 | 86.1 (86.0–86.3) | 92.0% |

**Production, 12 codebases**

| Ruleset | findings | left to triage (kept) | confirmed sites | uncertain | same keep/drop in all runs |
|---|--:|---|---|---|--:|
| Vygl Sense | 12,491 | 329, 314, 332 | 179, 166, 169 | 90, 87, 100 | 98.3% |
| Vygl Focus | 897 | 236, 241, 233 | 143, 140, 145 | 39, 44, 34 | 91.9% |
| semgrep-rules | 460 | 73, 74, 74 | 67, 68, 62 | 4, 3, 8 | 93.9% |
| GitLab SAST rules | 453 | 41, 40, 39 | 30, 29, 28 | 11, 11, 11 | 96.5% |

Against glm-5.3-flash (previous section):

- **Every between-ruleset conclusion holds.** In every run both vygl editions stay ahead of
  semgrep-rules and GitLab's rules on held-out detections (64–67 against 36–40 and 18–20) and
  on confirmed production sites (140–179 against 62–68 and 28–30); the verifier lowers F1 for
  every ruleset on both corpora.
- **Steadier.** Same keep/drop in all three runs on 88.7–95.3% of held-out and 91.1–93.3% of
  development findings (glm-5.3-flash: 73–86%, 77–84%). Pooled over the four rulesets, 5.7% of
  held-out findings change decision in at least one run (glm-5.3-flash 19.4%); development
  7.7% (19.8%).
- **More lenient.** Summed over the four rulesets it discards 22, 25, 26 of the 211 held-out
  detections (glm-5.3-flash 32, 39, 27) and removes fewer false alerts (Vygl Sense: 15–17 of
  50, against 20–23). Held-out precision 64.9–76.9% (glm-5.3-flash 66.0–81.0%; no verifier
  59.5–62.1%).
- **Closed after fix: no edition difference.** Vygl Focus 76.9–77.4%, Vygl Sense 70.4–75.0%.
  Over the six runs of the two models Sense is higher in two and Focus in four, by 1.9 to 6.6
  points each time.
- **Production: about twice as many confirmed sites, and the edition comparison changes.**
  qwen4-35b-a3b confirms about twice as many sites as glm-5.3-flash for every ruleset;
  qwen3.8-27b's single run (175, 137, 59, 27) sits with it. With qwen4-35b-a3b Vygl Sense
  confirms more sites than Vygl Focus in every run (179/143, 166/140, 169/145); with
  glm-5.3-flash they trade places. There are no human labels on production code, so which
  model's count is nearer the truth is not known; the Sense–Focus comparison in production
  depends on the verifier model.
- **Fewer uncertain answers** in production (Sense 87–100, Focus 34–44, against 171–202 and
  82–115); the production policy keeps them for triage.

### DeepSeek V4.1 Flash 1017

Runs 9 Dec 17:40 to 10 Dec 16:38. Integrity (`check_openrouter_runs.py dsv41flash DeepInfra`):
every verdict file complete, no error rows; 60,048 calls, all from DeepInfra and
`deepseek/deepseek-v4.1-flash-1017`; 146.7 M prompt and 20.1 M completion tokens, 0 reasoning
tokens; $7.77.

**Interruption and redo.** The OpenRouter account's balance ran out at about 20:50 on 9 Dec,
and from then on every call failed with HTTP 402. By then every CVE set and production Vygl
Focus, semgrep-rules and GitLab had finished in all three runs, with no error rows. Production
Vygl Sense (12,491 alerts) was part-way, and since the harness writes only at the end, nothing
of it was written. The runner was stopped on 10 Dec at 14:52; after a top-up, production Vygl
Sense was verified again from the start in all three runs (15:19 to 16:38), in fresh processes
with the same request (`run_openrouter_verify.sh` with `ONLY=dsv41flash`, which skips sets that
already have a verdict file; `resume_openrouter_when_funded.sh` waited for the balance). The
stopped attempt's logs are kept in `aborted-2026-12-09-402/` and are not used. In each run,
production Vygl Sense was therefore verified about 20 hours after the run's other sets; the
model, upstream and request were the same, but a redeployment by the upstream in between
cannot be ruled out. The decision to redo all three files from scratch was recorded before any
DeepSeek production result was read.

**Held-out, 252 CVEs** (values per run, run 1 first)

| Ruleset | TP, no verifier | TP | FP | precision | F1 | credited | closed %: mean (range) | same keep/drop in all 3 runs |
|---|--:|---|---|---|---|---|---|--:|
| Vygl Sense | 75 | 53, 55, 57 | 21, 20, 21 | 71.6–73.3% | 0.344–0.365 | 40, 43, 41 | 85.0 (79.6–89.1) | 92.6% |
| Vygl Focus | 72 | 55, 56, 56 | 18, 17, 16 | 75.3–77.8% | 0.357–0.365 | 42, 41, 41 | 83.1 (81.2–85.1) | 93.9% |
| semgrep-rules | 42 | 33, 33, 32 | 13, 13, 14 | 69.6–71.7% | 0.220–0.227 | 23, 23, 22 | 75.6 (75.0–75.9) | 94.0% |
| GitLab SAST rules | 22 | 18, 18, 18 | 5, 5, 5 | 78.3–78.3% | 0.136–0.136 | 14, 14, 14 | 82.4 (82.4–82.4) | 91.8% |

**Development corpus, 319 eligible** (in-sample for vygl-rules)

| Ruleset | TP, no verifier | TP | FP | precision | F1 | credited | closed %: mean (range) | same keep/drop in all 3 runs |
|---|--:|---|---|---|---|---|---|--:|
| Vygl Sense | 123 | 86, 86, 84 | 14, 13, 14 | 85.7–86.9% | 0.436–0.444 | 73, 73, 70 | 91.9 (91.2–92.4) | 93.1% |
| Vygl Focus | 132 | 93, 92, 97 | 9, 7, 12 | 89.0–92.9% | 0.469–0.481 | 75, 75, 78 | 96.2 (94.9–97.5) | 91.6% |
| semgrep-rules | 75 | 46, 50, 49 | 6, 7, 7 | 87.5–88.5% | 0.253–0.271 | 40, 42, 41 | 91.8 (91.1–93.0) | 94.4% |
| GitLab SAST rules | 64 | 50, 52, 53 | 7, 6, 7 | 87.7–89.7% | 0.271–0.285 | 41, 43, 43 | 93.4 (93.2–93.5) | 94.5% |

**Production, 12 codebases**

| Ruleset | findings | left to triage (kept) | confirmed sites | uncertain | same keep/drop in all runs |
|---|--:|---|---|---|--:|
| Vygl Sense | 12,491 | 158, 147, 141 | 75, 73, 69 | 53, 48, 45 | 99.5% |
| Vygl Focus | 897 | 139, 154, 137 | 70, 74, 65 | 41, 51, 43 | 94.9% |
| semgrep-rules | 460 | 35, 33, 37 | 23, 21, 23 | 10, 10, 12 | 95.4% |
| GitLab SAST rules | 453 | 19, 19, 20 | 8, 7, 8 | 11, 12, 12 | 98.9% |

Against glm-5.3-flash and qwen4-35b-a3b:

- **Every between-ruleset conclusion holds.** In every run both vygl editions stay ahead of
  semgrep-rules and GitLab's rules on held-out detections (53–57 against 32–33 and 18) and on
  confirmed production sites (65–75 against 21–23 and 7–8); the verifier lowers F1 for every
  ruleset on both corpora.
- **As steady as qwen4-35b-a3b.** Same keep/drop in all three runs on 91.8–94.0% of held-out
  and 91.6–94.5% of development findings. Pooled over the four rulesets, 6.8% of held-out
  findings change decision in at least one run (qwen4-35b-a3b 5.7%, glm-5.3-flash 19.4%);
  development 7.0% (7.7%, 19.8%).
- **The strictest of the three.** Summed over the four rulesets it discards 52, 49, 48 of the
  211 held-out detections (glm-5.3-flash 32, 39, 27; qwen4-35b-a3b 22, 25, 26) and removes the
  most false alerts (Vygl Sense: 29–30 of 50, against 20–23 and 15–17). Held-out precision
  69.6–78.3% (glm-5.3-flash 66.0–81.0%, qwen4-35b-a3b 64.9–76.9%; no verifier 59.5–62.1%).
- **Vygl Sense's detection edge does not hold with it.** Vygl Focus keeps more held-out
  detections in runs 1 and 2 (55 against 53, 56 against 55), Vygl Sense in run 3 (57 against
  56). Over the nine runs of the three models Sense keeps more in six, as many in one and fewer
  in two.
- **Closed after fix: no edition difference.** Vygl Sense 79.6–89.1%, Vygl Focus 81.2–85.1%.
  Over the nine held-out runs Sense is higher in four (glm-5.3-flash two, qwen4-35b-a3b none,
  DeepSeek V4.1 Flash 1017 two), by 1.3 to 7.9 points either way; on the development corpus
  Focus is higher in all nine.
- **Production: confirmed counts a little below glm-5.3-flash's for the vygl editions, and
  Sense ahead in two runs of three.** Vygl Sense 75, 73, 69 and Vygl Focus 70, 74, 65 confirmed
  sites (glm-5.3-flash 83, 94, 77 and 72, 79, 82); semgrep-rules 21–23 and GitLab 7–8
  (glm-5.3-flash 31–36 and 14–17). Across the nine runs Sense confirms more sites than Focus in
  seven; it trails in glm-5.3-flash run 3 (77 against 82) and DeepSeek V4.1 Flash 1017 run 2
  (73 against 74). qwen4-35b-a3b's counts are about twice glm-5.3-flash's, so a confirmed count
  says as much about the model as about the code; in every run of every model each vygl
  edition confirms more than twice as many sites as semgrep-rules and more than four times as
  many as GitLab's rules.
- **Least left for triage.** It keeps 141–158 of Vygl Sense's 12,491 production findings
  (glm-5.3-flash 315–323, qwen4-35b-a3b 314–332) and leaves the fewest uncertain (Vygl Sense
  45–53, Vygl Focus 41–51).

Status: as in the previous section, the CVE figures use the 22 Nov findings and will be
replaced after the rescoring; production figures do not depend on the scorer.

## A second scorer correction, and a parity gate before every result (7 Dec 2026)

Asked to make sure the TypeScript defect of 22 Nov could not recur, we added two checks.

1. **Routing test** (`tests/test_scorer_routing.py` in the rules repository). It derives
   from the rules themselves which rule directories apply to each target language, and fails
   if the scorer leaves any out. Against the scorer as corrected on 22 Nov it failed: vygl
   `c/` rules that declare `cpp`, vygl `typescript/` rules that declare `javascript`,
   GitLab's `c/` and `cpp/`, and semgrep-rules' `ai/`, `generic/`,
   `problem-based-packs/`, `yaml/`, `java/` (rules declaring Kotlin) and `kotlin/`
   (Scala) were not given to targets they apply to.
2. **Parity gate** (`scripts/scorer_parity.py`). For a completed run it rescans every scored
   file the way production does (the whole ruleset, the engine choosing the rules), rebuilds
   the evidence, re-runs the scorer's own `decide()`, and compares every case outcome with
   the run record. Each difference is then re-checked with a one-file scan, because large
   batches can hit per-rule timeouts that a production scan would not. Any confirmed
   difference fails the gate.

Parity on the runs reported so far (`parity-2026-12-07/`; these records predate the one-file
confirmation, which was done by hand for them):

| | held-out 252 | development 319 |
|---|---|---|
| Vygl Sense | 2 cases differ (TP 75 → 75, FP 50 → 49) | 1 differs (FP 66 → 67) |
| Vygl Focus | identical | 2 differ (TP 132 → 131) |
| semgrep-rules | identical | 1 differs (TP 75 → 76) |
| GitLab SAST rules | identical | identical |

The development differences for both vygl editions (CVE-2026-71979) come from the C/C++
routing gap; the semgrep-rules difference (CVE-2023-5318) from a rule filed outside its
language's folder. Two differences (CVE-2024-47818, CVE-2021-43857) disappear on a one-file
scan: batch timeouts in the parity scan, not scorer defects (the one-file confirmation was
added to the gate after this). One (CVE-2025-48951, Vygl Sense, held-out) is a scorer scan
that returned fewer findings for one PHP file than any rescan does, with no error recorded;
it could not be reproduced. The held-out comparisons between rulesets are unchanged by all
of these.

Correction (rules repository `04f4db9`, branch `library-sinks`): `Side.config_for()`
now gives each target every rule directory whose rules declare a language the engine applies
to it, plus language-independent rules and the engine's JavaScript-on-TypeScript behaviour;
for semgrep, directories that fail validation are left out, because semgrep refuses a whole
scan otherwise. Production scans are unaffected: they always ran the whole ruleset over
each codebase.

Because the instrument changed again after results were seen, every CVE run is being
rescored for every ruleset with the corrected scorer, twice and without a scan cache, to
detect unstable scans (`rescore_lane.sh`, output `out/final-v3/`). The first rescoring
attempt ran two lanes in parallel; the machine was overloaded, one Vygl Sense JavaScript
batch hit the 1,800 s process timeout (98 scans failed) and some Vygl Focus scans hit
resource limits. Those records were discarded, the process timeout was raised to 14,400 s,
and the rescoring restarted on 9 Dec in one sequential lane. The new figures will replace
the current ones only after the parity gate passes for every ruleset on the new records and
the two passes agree; both versions will be kept.

Lesson: the first defect was found because one ruleset's result looked odd, and the same
hypothesis was not tested on the other rulesets. The routing test, the parity gate and a
double scan now run for every ruleset before any CVE result is reported.

## Extension to 252 cases and the B′ test

- Owner's decision: grow H1 to 256. Protocol section 7c written before any further
  labelling: stages 2–4 of the same lists; stage 1 is spent for rule work; one repaired
  ruleset B′ to be frozen before any stage 2–4 tree is scanned.
- Labelling: 562 more candidates, each labelled twice (`heldout/h1/labels`, `labels2`).
  Agreement over all 843 double-labelled candidates: raw 0.943, kappa 0.905.
- Selection (`heldout/h1/stage4/funnel.json`): **252 scored, not 256.** NuGet's list of 38
  candidates yields 12 of its quota of 16; the shortfall is reported, not filled
  (protocol 7c). The other seven quotas are met. 698 ranks consumed: 90 unusable, 319
  out of scope, 37 labeller disagreements, 252 scored. Stage 1's 64 are a subset;
  the new cases are 188 (`stage4/stages2-4.yaml`). Largest classes of the 252: XSS 41,
  path traversal 30, command injection 23, code injection 16, SSRF 16.
- B′ (`6d93193`, branch `library-sinks`), frozen and pushed before the scan: one change,
  child_process sinks bound through aliases held in the same file. Development
  evidence: no change in in-house findings (0 → 0) or development-CVE findings (32 → 32);
  supported by fixtures and probes only. A Ruby file-read companion from the same pass
  was withdrawn before the freeze (257 sites on a Ruby library sample against 120 for
  0.4.1; fires on vulnerable and fixed development trees alike). Patch kept in
  `out/audit/fix/library-sinks.ruby-withdrawn/`. During this work the agent ran a
  filesystem-wide `find` that may have listed directory names under `heldout/`; it
  reports reading none of the output. Recorded as a possible, minor exposure.
- Trees: 376 fetched, 0 missing. Scoring started with the corrected harness
  (`scripts/run_heldout2_bench.sh` → `out/final-h2/`).


## The scorer correction (22 Nov 2026)

While diagnosing the five held-out detections that B lost (Step 5c), three of the five
vulnerable files were scanned directly with B's ungated JavaScript audit rules for
`child_process` and `eval`/`vm`, and the rules **fire at the annotated lines**. The files
are TypeScript. In a production scan (the whole ruleset over a directory) a JavaScript
rule runs on `.ts` files, on both engines; verified on two of the files. The scorer does
not scan that way: `vygl_rules/eval/cve.py` `Side.config_for` gives a `.ts` target only
the `<rules>/typescript` directory. The audit moved shared sinks from TypeScript
companions to one JavaScript owner ("a JavaScript rule also runs on TypeScript files",
`ingest/audit_gates.yaml`), which is correct in production and invisible to the scorer.

The defect is not specific to B. It under-scores **every** ruleset on TypeScript files:
semgrep-rules keeps 157 of its 173 JavaScript rule files applicable to TypeScript under
`javascript/` and only 25 files under `typescript/`. Cases with an annotated TypeScript
file: 21 of the 319 eligible development CVEs, 7 of the 64 held-out. The published Part
two figures and Step 5c therefore understate all three rulesets on those cases, by an
unknown and unequal amount.

Correction: for TypeScript targets the scorer now passes both `typescript/` and
`javascript/`, and the engine's own language filter decides. Applied identically to all
benchmark trees and to every ruleset. This is a change to the measuring instrument made
after seeing a result, so both scorings are kept: Step 5c stands as run, and the
corrected rescoring of the same rules on the same trees goes to `out/final-tsfix/`
(`scripts/run_tsfix_bench.sh`). Stages 2–4 are scored with the corrected harness only,
which is fixed here before any of their trees is scanned.

Consequence for Step 5c's reading: "the audit lost five held-out detections" is partly a
measurement artifact. Two losses are real under either scoring (`Node.child.exec(...)`
on a module held in an object property; a Ruby `File.open` outside Rails). The rescoring
decides the rest.


## Appendix — first scoring of the first 64 cases, as run (superseded)

Run records: `out/final/{heldout,dev-cve}-{A,B,Cprime}/`, in-house scans
`out/final/repos-{A,B}/`; tables by `scripts/step5_tables.py` →
`out/final/step5_cve_tables.json`. A = vygl-rules 0.4.1 (`3c961c8`), B = post-audit
(`14fd961`), "−" = audit tier dropped, C = semgrep-rules `b26496d7` on semgrep 1.173.0,
C′ = the same rules on opengrep 1.25.0. Scorer v2, site level; intervals are Wilson 95%.

**Held-out H1, stage 1 (64 CVEs never used for rule work) — the primary result**

| | TP | FP | FN | TN | precision | recall | F1 | accuracy |
|---|--:|--:|--:|--:|---|---|--:|--:|
| A 0.4.1 | 18 | 10 | 44 | 47 | 64.3% [45.8, 79.3] | 29.0% [19.2, 41.3] | 0.400 | 0.546 |
| A− | 13 | 8 | 49 | 49 | 61.9% [40.9, 79.2] | 21.0% [12.7, 32.6] | 0.313 | 0.521 |
| **B post-audit** | 13 | 8 | 49 | 50 | 61.9% [40.9, 79.2] | 21.0% [12.7, 32.6] | 0.313 | 0.525 |
| B− | 13 | 7 | 49 | 51 | 65.0% [43.3, 81.9] | 21.0% [12.7, 32.6] | 0.317 | 0.533 |
| C Semgrep | 9 | 4 | 53 | 55 | 69.2% [42.4, 87.3] | 14.5% [7.8, 25.3] | 0.240 | 0.529 |
| C′ | 9 | 4 | 54 | 56 | 69.2% [42.4, 87.3] | 14.3% [7.7, 25.0] | 0.237 | 0.528 |

Unresolved positives/negatives: 2/4 (A), 2/3 (B), 2/2 (C); shown, not dropped.
Paired exact McNemar on detection: B vs A, 0 cases only B / 5 only A, p = 0.0625;
B vs C, 7 / 3, p = 0.34; A vs C, 12 / 3, p = 0.035. On detection that also goes quiet
after the fix: B vs A 1 / 3, B vs C 2 / 3, A vs C 4 / 3, none distinguishable.

**The audit did not improve the held-out result; it lowered recall and left precision
where it was.** B detects 5 fewer held-out CVEs than A and none that A misses. In B the
audit tier contributes nothing on held-out code (B = B− in detections); in A it
contributed exactly those 5. All 5 were reported in A by an audit rule of a framework the
file does not use, at a real sink of the right class in **library code**:
`exec(command)` in two npm packages (reported by Koa / NestJS / Next companions),
`eval(code)` and `vm.runInContext` in two more (NestJS / Next companions), and a
`File.open` in a Ruby gem. The framework gate, introduced because the same behaviour was
noise in the in-house applications, removes them. Two of the five went quiet after the
fix in A (credited), two persisted, one had its site removed.

What this shows, stated plainly: the development evidence was application code, where
"any function parameter reaches a dangerous sink" is mostly noise; published CVEs sit
largely in libraries, where a function parameter *is* the attacker-controlled input. The
gate optimised for the first and cost the second. The in-sample gain did not transfer.

By whether the fix changes the annotated line (first labeller's flag): changed (n=46)
A 13 detected / 7 credited, B 10 / 5, C 8 / 5; unchanged (n=18) A 5 / 0, B 3 / 0, C 1 / 1.
No configuration detects anything in RubyGems (B), NuGet (A, B) or crates.io (all).

**Development CVE corpus (401 CVEs, 319 eligible; in-sample, rules were tuned on it)**

| | TP | FP | FN | TN | precision | recall | F1 | accuracy |
|---|--:|--:|--:|--:|---|---|--:|--:|
| A 0.4.1 | 119 | 63 | 174 | 225 | 65.4% [58.2, 71.9] | 40.6% [35.1, 46.3] | 0.501 | 0.592 |
| A− | 97 | 48 | 194 | 238 | 66.9% | 33.3% | 0.445 | 0.581 |
| **B post-audit** | 124 | 44 | 170 | 237 | 73.8% [66.7, 79.9] | 42.2% [36.7, 47.9] | 0.537 | 0.628 |
| B− | 107 | 31 | 187 | 250 | 77.5% | 36.4% | 0.495 | 0.621 |
| C Semgrep | 73 | 37 | 242 | 274 | 66.4% [57.1, 74.5] | 23.2% [18.9, 28.1] | 0.344 | 0.554 |
| C′ | 74 | 37 | 237 | 270 | 66.7% | 23.8% | 0.351 | 0.557 |

A reproduces the Sep 2026 baseline to within two cases (119/63 here, 121/65 then; the
difference is in unresolved scans, 26 positives unresolved now). B vs A: +5 TP, −19 FP;
credited detections 31 only B / 13 only A, p = 0.0096. C reproduces the baseline exactly.
This is the in-sample improvement the gate measurements predicted; the held-out table
above is the test of whether it generalises, and it does not.

**Eleven in-house repositories (in-sample)**: findings 5,029 (A) → 435 (B), audit-tier
findings 4,170 → 59, rules firing 161 → 69. Confirmed issues with a finding within 6
lines: 18 of 40 in A, 18 of 40 in B, the same 18 (`adjudication/confirmed_issues_corrected.json`
holds 40 entries; the earlier "17 of 44" used a different count). So on this corpus the
audit removed 91% of findings without losing a confirmed issue.

**Standing of the claims.** Supported: on application code like the in-house
repositories the post-audit ruleset is far quieter at equal confirmed-issue coverage
(in-sample, one organisation's code). Supported in-sample only: higher precision and F1
on the development CVE corpus. **Not supported, and contradicted in direction: that the
audit improves precision, recall or F1 on unseen CVEs.** Against Semgrep on held-out
data, both vygl versions detect more (13 and 18 vs 9) at lower point precision; only
0.4.1's detection lead is statistically distinguishable at n = 64, and no difference in
credited detections is.

No rule has been changed in response to these results. If one is (for example an
ungated owner for process-execution and code-evaluation sinks in library code), stage 1
becomes a development set from that moment, and the next 64 cases of the same ordered
lists (stage 2, not yet labelled or scanned) are the held-out test of that change.

