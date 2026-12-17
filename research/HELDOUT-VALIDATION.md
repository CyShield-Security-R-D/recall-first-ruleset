# Held-out validation on production code

**Status of the open question.** PAPER.md §1 states: *"Independent held-out validation remains
future work."* This document reports that validation. It was run on 11 private production
repositories that the ruleset was never tuned against, with ground truth established by manual
source review rather than by the LLM verifier whose behaviour was also under test.

The headline result is not flattering to the ruleset, and it changes one of the paper's framing
claims: **on held-out code the false-positive load is not the price of recall-first tuning.** It is
dominated by a small number of pattern defects, which were fixed without measurable recall loss.

---

## 1. Setup

| | |
|---|---|
| Corpus | 11 production repositories (a 12th was inaccessible), ~90 MB, Go + TypeScript + Python |
| Engine | `semgrep` 1.173.0, identical flags for both rulesets, identical checkouts |
| vygl-rules | 1,833 rules (v0.2.1 bundle) |
| Baseline | `semgrep/semgrep-rules` @ `40b8c63` (2026-07-29), 2,150 rules |
| IaC engine | `checkov` 3.3.11 (Apache-2.0) — the platform's production IaC scanner, included so the comparison is stack-vs-stack |
| Comparison scope | `metadata.category == security` — vygl-rules is entirely security rules, so scoring it against best-practice and i18n rules would be meaningless |
| Ground truth | **1,674 findings adjudicated by hand** — 1,177 of vygl's 2,167 (54%), 497 of Semgrep's 768 (65%) |

Raw volume on the corpus: **vygl 2,167 security findings from 139 rules**; **Semgrep 768 security
findings from 78 rules** (of 7,657 total, the remainder being non-security categories).

Precision is estimated per rule from uniform random samples, plus deterministic censuses where a
rule's target library is provably absent, then weighted by finding volume. Intervals are
Monte-Carlo credible intervals over the per-rule posteriors. An independent unstratified sample of
20 vygl findings returned 1 true positive (5.0%), inside the stratified interval.

---

## 2. Results

### 2.1 Per finding, and after deduplication

Duplication is asymmetric between the two rulesets, so it must be reported explicitly: vygl-rules
repeats its *true positives* (35 confirmed-TP findings sit on 14 distinct sites), while Semgrep
repeats its *false positives* (one rule accounts for 268 findings on a single line). Per-finding
precision therefore flatters vygl and penalises Semgrep.

| Level | vygl-rules | Semgrep CE |
|---|--:|--:|
| L0 as shipped | 2,167 findings · **6.2%** (4.3–8.7) | 768 · **11.5%** (8.0–15.7) |
| L1 redundant rules removed | 2,117 · **5.5%** | 763 · **11.4%** |
| L2 + one report per site | 1,536 · **4.0%** (2.6–5.8) | 474 · **17.7%** (12.3–24.3) |

Deduplication is a measurement correction, not a remediation: it *lowers* vygl's measured precision
because the duplication sat on its true positives. The gap widens from 1.9× to 4.4×.

### 2.2 With the LLM verifier

Verifier behaviour was measured against manually-established ground truth, not against itself:

| | clears a real FP | keeps a real TP |
|---|--:|--:|
| vygl-rules | **86.1%** (n=552) | **93.1%** (n=29) |
| Semgrep CE | **83.3%** (n=78) | **83.3%** (n=18) |

The verifier is a genuine asset and it is **not** tuned to vygl's failure modes — it behaves
equivalently on Semgrep's output. Fully deduplicated and verified: vygl **258 reports at 22.2%**
precision, Semgrep **135 at 51.8%**.

It does not rescue the volume problem. Paying an LLM call per finding to discard a `dict.get()` is
expensive noise suppression where a two-line pattern fix is free.

### 2.3 Scored as deployed stacks, not as single tools

> **Correction (18 Sep 2026).** The figures in this section were recomputed from
> `adjudication/confirmed_issues.json` after a site-matching defect was found in the original
> scorer: it reduced every finding to its **start line** before matching issues within ±6 lines.
> Checkov reports whole-file IaC checks as a **range** (`CKV_DOCKER_3` on a Dockerfile runs from
> line 1 to the last line), so an issue on the last line of a 15-line file sat 14 lines from the
> recorded site and scored as a miss — for the very check designed to catch it. Ten issues were lost that way. The stack total of **30**
> reported previously was also a naive `17 + 13` sum assuming the two tools never overlap.
> Corrected, and scored by a class-aware rule that requires the firing rule to claim a kindred CWE:
> **28 of 37** here, **35 of 44** on the current pool. Full derivation and the per-issue matrix are
> in the evaluation workspace (`out/reconciliation.md`, `out/issue_matrix.csv`).


37 real issues were confirmed by source review. vygl-rules and Semgrep overlap on **4** of them
(one TLS-verification issue, one path traversal and two ReDoS issues). An earlier count of 3
omitted the TLS issue, which Semgrep files under CWE-319 and vygl under CWE-295 — the same defect,
different CWE tag.

vygl-rules covers application code *by design*; the Vygl platform covers infrastructure with
**Checkov** (Apache-2.0, 1,358 checks active in production). Scoring vygl-rules alone against a tool
that spans both surfaces is apples-to-oranges, so Checkov 3.3.11 was run over the same corpus with
the same exclusions (`vendor/` skipped — without that, 147 of its 258 findings come from vendored
argocd and cert-manager manifests) and scored on the same issue set.

| Surface | Issues | vygl-rules | + Checkov | Semgrep CE |
|---|--:|--:|--:|--:|
| Application code (Go / TS / Python) | 20 | **18 (90%)** | — | 6 (30%) |
| Infrastructure, CI, config | 17 | 0 (0%) | **10 (59%)** | **17 (100%)** |
| **Total** | **37** | 18 (49%) | **28 (76%)** | 23 (62%) |

**The stack out-recalls the single tool, 76% to 62%** — though on this pool the difference is
*not* statistically significant (McNemar exact, 14 stack-only vs 9 Semgrep-only, p = 0.40).
On the 44-issue pool the margin is wider (80% to 55%, 20 vs 9) and still short of the 0.05
bar, p = 0.061. The one comparison that does clear it is application code alone, where
vygl-rules beats Semgrep 14 to 2 on discordant issues, **p = 0.0042**. vygl-rules wins application code by a wide
margin, in classes Semgrep did not report at all here: client-side token storage (CWE-922, 8
issues), insecure framework configuration and debug settings (CWE-16 and CWE-489, 3), a hardcoded
framework secret (CWE-798, 1), XSS (CWE-79, 1) and a server without timeouts (CWE-400, 1).
Checkov recovers 10 of the 17 infrastructure issues. Its seven misses are informative rather than
embarrassing: two network-exposure findings (CWE-284) carry an explicit Checkov skip with a
documented reason (an accepted risk, not a blind spot), one is a reverse-proxy configuration
(CWE-444) — Checkov has no nginx framework — one is committed key material (CWE-798), and three are
CI actions pinned to mutable tags (CWE-1357), a CI surface Checkov did not scan here. Every miss is a surface or policy boundary, not a
detection failure inside a surface it covers.

Volume and precision, with and without Checkov:

| Configuration | Findings | Precision |
|---|--:|--:|
| vygl-rules 0.2.1 alone | 2,167 | 6.2% (4.3–8.7) |
| Checkov alone | 111 | 45% (26–66, n=20) |
| vygl-rules 0.2.1 + Checkov | 2,278 | 8.1% |
| Semgrep CE (security) | 768 | 11.5% (8.0–15.7) |
| vygl-rules **0.3.0** + Checkov (after the fixes) | 956 | not re-adjudicated |

Checkov's precision comes from a 20-finding random sample under the same protocol: 9 real (a hardcoded
credential, containers running as root, mutable image tags)
against 11 not (HEALTHCHECK and imagePullPolicy hygiene, mock breach data, and ExternalSecret
*references* mistaken for secrets).

Note that pooled recall is an upper bound for both tools — the denominator is what the two found
between them, so a vulnerability neither caught is invisible.

---

## 3. Why the false positives happen

A static audit of all 1,833 rules found seven defect classes. These are pattern bugs, not
recall/precision trade-offs.

| | Defect | Scope | Corpus impact |
|---|---|---|---|
| **D1** | Sink receiver is an unbound metavariable — `$X.$M(...)` matches any object | 305 rules | **53% of findings** |
| **D2** | A `pattern-sources` entry that the rule's own `pattern-sinks` also matches | 7 rules | 345 findings |
| **D3** | Framework in the namespace, no framework requirement in the rule | 1,453 rules (79%) | 576 certain FPs |
| **D4** | Sanitizers named in the message, absent from the logic | 292 rules, 145 self-defeating | rule fires *after* its own advice is applied |
| **D5** | No production / non-production distinction (`paths.exclude` unused) | all 1,833 | 288 findings |
| **D6** | Attribute rules that do not constrain the element | JSX/template rules | 74 findings |
| **D7** | `severity` and `confidence` anti-correlated with measured precision | ruleset-wide | HIGH → 0.0%, ERROR → 0.0%, WARNING → 8.4% |

Worked example of D1 + D2, the two largest contributors:

```yaml
# python/fastapi/ssrf-outbound-request — 383 findings, 0 real
- pattern: $CLIENT.$METH($URL, ...)          # $CLIENT unbound: dict.get() matches
  metavariable-regex: {metavariable: $METH, regex: ^(get|post|...)$}

# python/paramiko/sftp-path-traversal-taint — 280 findings, 0 real
source: os.environ.get(...)     sink: $SFTP.get($X, ...)   # the source IS the sink
```

paramiko does not appear anywhere in the corpus.

### 3.1 Why the existing quality gates did not catch this

This is the most transferable finding. vygl-rules has a contract linter, a paired fixture for every
rule, a gap harness and a noise benchmark. **All of it passed.**

- **Fixtures prove the wrong property.** `paramiko.sftp-path-traversal-taint` passes
  `semgrep --test` while firing 280 times on a corpus with no paramiko. A paired fixture proves
  "fires on the bug" and "quiet on a near-miss of the same shape" — never "quiet on unrelated code".
  Every fixture is written by the rule's author, in the rule's world, so it shares the rule's blind
  spot. **The missing gate is a negative-control corpus.**
- **The noise benchmark's corpus is the wrong kind of code.** `benchmark/noise_report.md` reports
  *"Super-noisy: 0"*. The gate needs density ≥ P90 **and** ≥ 1.0 findings/KLOC; Python's P90 in that
  run is 0.116, so the absolute floor is the only binding clause. On this corpus
  `fastapi.ssrf-outbound-request` measures **2.69/KLOC** and `paramiko.sftp-path-traversal-taint`
  **1.96/KLOC** — both would have tripped it. The threshold is fine; the corpus is framework and
  library source (fastapi docs, strapi, laravel), which does not exercise the idioms these rules
  collide with. **A library is not a representative sample of the code customers scan.**
- **CI tests only the shipped engine.** Six Solidity rules fail to load on upstream Semgrep 1.173.0
  despite passing under OpenGrep.

---

## 4. Remediation, and what it cost

Four prototype fixes were applied and measured before any large-scale change:

| Rule | Defect | Before | After | Own fixture |
|---|---|--:|--:|---|
| `python.fastapi.ssrf-outbound-request` | D1 | 383 | **1** | passes |
| `python.paramiko.sftp-path-traversal-taint` | D1+D2 | 280 | **0** | passes |
| `typescript.react.javascript-url-href` | D6 | 74 | **21** | passes |
| the two PRNG rules | D5 | 234 | **6** | n/a (paths only) |

**971 findings → 28**, which is 45% of everything vygl-rules reported on this corpus, with no
fixture regressions and no true positive among the removed findings. That is the central empirical
claim of this validation: **the false positives were removable at zero measurable recall cost.**

The remaining work was then carried out at scale (D1 across 45 rules, D3 across 531, D4 across 33),
each change verified against the rule's own fixture. Two lessons from that phase are worth
recording because they generalise:

1. **A passing fixture is necessary but not sufficient.** Several rules were narrowed in ways that
   passed `semgrep --test` yet lost real detection shapes — an Express handler behind middleware, a
   jQuery traversal chain, an HTTP client held on `self`. Catching over-*narrowing* needs a second
   gate: a **positive-control corpus** of known-vulnerable shapes per rule class, alongside the
   negative control that catches over-firing.
2. **Gating on a framework is wrong when the defect is not framework-specific.** Gating
   `jwt-in-localstorage` on react/vue/angular removed 39 of 41 findings including confirmed true
   positives — storing a token in `localStorage` is a browser-storage defect with no library
   involved. That change was reverted.

---

## 5. Honest limits

- Pooled recall is an upper bound; a vulnerability neither tool found is not in the denominator.
- Precision is estimated from stratified sampling plus censuses, not enumerated. Intervals given.
- Accuracy over a pooled candidate universe is dominated by noise volume and is the weakest of the
  four metrics reported here.
- The verifier parameters were measured on the platform's deployed pack, which blends
  `semgrep-rules` with GitLab SAST and LGPL rules, and were applied to the local controlled scan.
- Intrafile taint only, for both tools.
- The engine is not bit-reproducible: repeat scans of the largest repository under identical
  settings differed by one finding in ~980.
- One repository of twelve was inaccessible and is excluded throughout.

---

## 6. What this changes in the paper

- §1's "independent held-out validation remains future work" is now answered; this document is that
  validation and should be cited from it.
- The comparison must be framed **stack vs stack**. vygl-rules is an application-code ruleset by
  design; pairing it with Checkov for IaC — which is how the platform actually runs — takes confirmed
  recall to **81% against Semgrep Community's 62%**. Reporting vygl-rules alone against a tool that
  spans both surfaces understates the deployed system.
- The recall-first framing needs qualifying. On held-out application code the recall advantage is
  **real and large** (85% vs 30%). The false-positive load, however, is not the cost of that
  advantage — it is dominated by unbound receivers, self-matching sources and ungated framework
  packs, all of which were removed without measurable recall loss.
- The verifier's value is confirmed and is **ruleset-independent**: it clears ~85% of false
  positives on both vygl-rules and Semgrep CE while keeping ~90% of real findings. It should not,
  however, be presented as the answer to D1-class defects.

## 3. The shipped 0.3.0 ruleset, re-measured (18 Sep 2026)

Everything in §2 is **0.2.1**. The section below re-runs the same corpus with the same engine
(semgrep 1.173.0) and **byte-identical scan flags** against vygl-rules **0.3.0**
(`6749c1b`, confirmed current via `git ls-remote`). The ruleset is the only variable.

Of 1,833 rules, **1,293 are behaviour-identical and 540 changed**; none were added or removed.

### 3.1 Volume fell 61% and the detected issue set did not move

| | 0.2.1 | 0.3.0 |
|---|--:|--:|
| Raw findings | 2,167 | **845** (&minus;61%) |
| Distinct sites | 1,536 | 665 |
| Confirmed issues detected | 18 | **18** |

The retained set is **byte-identical**: all 18, none lost, none gained, checked against the full
44-issue pool rather than only the issues vygl already found. Per repository the cut ranges from
&minus;13% (Repo A) to &minus;78% (Repos C and F). In-house repositories are labelled Repo A to Repo K, as in the published report; the letters do not follow the repositories' names.

### 3.2 The precision verdict reverses

| Configuration | Verifier | Precision | Recall | F1 |
|---|---|--:|--:|--:|
| vygl-rules 0.3.0 | no | 2.7% | 40.9% | 5.1% |
| vygl-rules 0.3.0 | yes | 16.1% | 38.1% | 22.6% |
| **vygl-rules 0.3.0 + Checkov** | **yes** | **21.1%** | **70.3%** | **32.4%** |
| Semgrep Community | yes | 21.3% | 45.5% | 29.0% |

On 0.2.1 the honest summary was that Semgrep won every precision-side metric by a wide margin.
That is no longer true: verified, the 0.3.0 stack **matches Semgrep's precision at roughly 1.5×
its recall**, and leads on F1.

**This corpus produced the 0.3.0 fixes.** It is a development set from 0.3.0 onward and every
figure in §3 is in-sample. The uncontaminated measurement is a CVE benchmark built from 16,406
OSV advisories carrying fix commits, none seen during rule development; that is a separate run
and is not reported here.

### 3.3 The defect class changed; the proportion did not

0.2.1's noise was 53% unbound sink receivers. Those are fixed. What remains, of 845 findings:

| Source | Findings |
|---|--:|
| Seed / fixture scripts (Django management commands that generate demo data) | 230 |
| Duplicate rule pair firing on identical lines (`random`, `random-insecure-token`) | 109 |
| Eight named rule defects | 216 |
| Same-rule duplication (angular/react/vue copies) | 34 |
| Test paths | 29 |

The named defects are matching failures, not tuning: `unbounded-request-body` matches the
**response** body of outbound calls; `hardcoded-credentials` keyword-matches event-name constants that
contain "Password"; `concat-sqli` fires on fully parameterised statements with `?`
placeholders and bound arguments.

Deduping one rule pair and excluding seed scripts would take **Repo D alone from 430 to ~201**
findings while losing essentially nothing — exactly **one** non-seed randomness site exists in
that repository. None of this needs new detection logic.

### 3.4 Two real issues the ground truth never contained

A census of 249 finding sites found two vulnerabilities absent from the 44-issue pool: one path
traversal combined with missing authentication (CWE-22 with CWE-306) and one credential exposure
through a URL query string (CWE-598). Only their weakness classes are given in this public record.
Both were in the corpus throughout and no configuration in the original study surfaced them.
Recall here is *relative recall against pooled truth*, so the true recall of every configuration
in this document is lower than reported, by an unknown amount.
