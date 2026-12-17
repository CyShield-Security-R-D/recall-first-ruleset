# The recall loop — an autonomous method for closing detection gaps

**Objective.** Raise vygl-rules' true-positive recall until it beats Semgrep Community by a
decisive margin on neutral labelled corpora, then stop when the marginal gain per iteration falls
below engine noise. Precision is a *budget*, not a target: the platform runs an LLM verifier
downstream that clears ~86% of false positives while keeping ~93% of true positives
([HELDOUT-VALIDATION.md](HELDOUT-VALIDATION.md) §2.2), so extra noise is acceptable up to the point
where per-finding verification cost stops being worth the recovered bug.

---

## 1. Why a loop, and why this one

The previous validation round optimised the other axis: it removed 971 of 2,167 findings on
held-out code at no measurable recall cost. That work left an unanswered question — *what is vygl
failing to detect at all?* — and it plausibly made the answer worse: the same commit that bound
sink receivers and gated framework packs (`e137aea`, 2026-08-19) also anchored taint sources to
framework request objects across the ruleset. Anchoring removes false positives by construction.
It also removes true positives by construction, and nothing in the existing gates measures that.

The gates that exist all prove the wrong property for recall:

| Gate | Proves | Blind to |
|---|---|---|
| `semgrep --test --strict` (1,833 paired fixtures) | each rule fires on *its own* example | anything the rule's author did not imagine |
| `benchmark/noise.py` | rules are quiet on benign code | rules that are quiet on *vulnerable* code |
| `benchmark/score.py` on DSVW/NodeGoat/DVWA/OWASP | recall on four apps | apps the ruleset was tuned against |

So the loop needs a *discovery* corpus whose ground truth was not authored by us, and a *scoring*
corpus that is neutral and labelled. It uses different corpora for each.

## 2. Corpus tiers

**The scoring corpus is organic real code.** OWASP Benchmark and Juliet are *synthetic* suites:
their vulnerable shapes are constructed, each test case is a self-contained servlet or method
written to exercise one sink, and nothing in them resembles the structure of a real application.
They are useful as regression guards — a change that drops OWASP recall has almost certainly
broken something — but optimising against them produces rules that score well and find nothing.
§7 records an instance of exactly that, caught and reverted.

**Tier A — discovery (where are we blind?).** Not used for headline numbers.

- **Organic differential.** `benchmark/recall_gap.py` runs both rulesets over ~1.1 GB of real
  code — 34 corpora spanning mature libraries, production applications and deliberately-vulnerable
  apps — and treats every security finding the oracle reports that vygl does not report at the
  same site as a capability gap. This is the gate HELDOUT-VALIDATION §3.1 identified as missing,
  built for the recall direction: *a library is not a representative sample of the code customers
  scan*, and neither is a fixture.
- **Oracle fixtures.** `benchmark/semgrep_gap.py` runs vygl over `semgrep-rules`' own paired
  fixtures. Semgrep sits at 100% here by construction, so this is a *diagnostic*, never a
  scoreboard.

**Tier B — scoring (are we winning?).**

- **Real CVEs in real projects** (`benchmark/groundtruth/cve/`, scored by
  `benchmark/score_cve.py`). Ground truth is each project's own fixing commit. Every entry pins
  the vulnerable commit *and* the fix, so a rule only gets credit when it fires before the fix
  **and is quiet after it** — a rule that fires on both is matching the shape of the code, not
  the defect. No synthetic benchmark can test that property.
- Documented-catalogue apps: DSVW, NodeGoat, DVWA, DVBank Lab, Juice Shop, WebGoat.

**Tier C — regression guards only.** OWASP Benchmark 1.2, NIST Juliet. Watched for drops, never
optimised against. A change justified *only* by a Tier C delta is rejected.

## 3. Measurement protocol

**Provenance.** Every number in this document was produced by
[`vygl-rules`](../README.md) at commit **`a13e75f`**
(`a13e75fe2fb8c9d36350ec203158035b4eb49940`, bundle `0.3.0+5c2567d9de93`, 2,070 rules),
against `semgrep/semgrep-rules` @ `b26496d`. The harnesses (`benchmark/score_cve.py`,
`fetch_cve.py`, `recall_gap.py`) and the 211-CVE ground truth live in that commit, so the
results are reproducible from it. Baseline rows are `6749c1b`, its parent.


**Each ruleset is scored on its own production engine.** vygl-rules on **opengrep 1.25.0**
(`--taint-intrafile`, what the platform ships); semgrep-rules on **semgrep 1.177.0**. Scoring a
ruleset on a foreign engine measures engine compatibility, not rule recall.

Both sides get `--x-ignore-semgrepignore-files` — the corpora live under `vendor/`, which the
engines' default ignore file silently drops (without it opengrep scans **zero** files and reports a
clean bill of health). Every run records both sides' scanned-file counts so an asymmetric target
set can never go unnoticed.

Coverage of an oracle finding, in decreasing strictness: `exact` (same line, shared CWE) ·
`window` (±3 lines, shared CWE) · `agnostic` (same line, different CWE — same defect under another
taxonomy, credited but counted separately) · `missed`.

## 4. The iteration

1. **Harvest** — refresh Tier A; cluster misses by oracle rule.
2. **Root-cause** — assign each cluster exactly one primary cause:
   `param-source` · `missing-sink` · `no-rule` · `narrowed-by-gate` · `engine-limit` ·
   `oracle-disputed`.
3. **Assess viability** — recoverable positives × confidence the fix generalises, against the
   noise it admits. A fix is rejected when the pattern cannot be expressed without matching
   arbitrary code, or when the defect needs interprocedural dataflow the production engine lacks.
4. **Fix** — narrowest change that generalises. Every new/changed rule keeps a paired fixture.
5. **Gate** — `make lint` · `make test --strict` (no fixture regressions) · Tier B recall
   non-decreasing per corpus · Tier A coverage up.
6. **Record + check plateau** — `recall_gap.py --compare` diffs consecutive snapshots. Plateau when
   coverage moves less than run-to-run engine noise (~0.1% on the largest corpus).

---

## 5. Iteration 0 — baseline and the systemic finding

### 5.1 The dominant root cause: context-anchored taint sources

Oracle fixtures, C# SSRF (`vendor/semgrep-rules/csharp/lang/security/ssrf/`, 26 annotated
positives across 4 files). vygl ships four matching rules — `ssrf-httpclient`,
`ssrf-webclient-webrequest`, `ssrf-restsharp`, `ssrf-flurl` — with the right CWE and complete sink
inventories. **It detects none of the 26.**

The sinks match. The *source* does not. vygl requires the tainted value to arrive through a
framework request object:

```yaml
# rules/csharp/aspnetcore/ssrf-httpclient.yaml — pattern-sources (abridged)
- pattern: $REQ.Query[...]            # ... 30 more request-shaped sources
  pattern-either:
    - pattern-inside: "$RT $FN(..., HttpRequest $REQ, ...) { ... }"
    - pattern-inside: "class $C : Controller { ... }"
```

The oracle instead accepts **any method parameter** as the source, and marks the rule
`confidence: LOW, subcategory: audit`. Its rule (`csharp/lang/security/ssrf/http-client.yaml` in
semgrep-rules) matches any method that creates an `HttpClient` and passes one of the method's own
parameters into `GetAsync`, whatever kind of method it is.

Real handlers delegate. The controller takes the request and passes a string down to a helper, and
from the helper's point of view the taint is a parameter. vygl cannot see any of it.

**Scope.** This is not one rule. Across the ruleset:

| lang | taint rules | context-anchored source | | lang | taint rules | context-anchored source |
|---|--:|--:|---|---|--:|--:|
| go | 89 | **96%** | | python | 143 | 73% |
| typescript | 74 | **95%** | | java | 113 | 52% |
| csharp | 71 | **92%** | | scala | 25 | 52% |
| javascript | 104 | **88%** | | rust | 31 | 29% |

**504 of 880 taint rules (57%)** can only fire when taint enters through a framework request
object. That is the ruleset's recall ceiling, and it is self-imposed.

### 5.2 Prototype and viability

A companion rule at audit tier — same sinks, source = a `string`/`Uri`/`object` method parameter,
`confidence: LOW`, `subcategory: [audit]` — was measured on both axes:

| | before | after |
|---|--:|--:|
| Oracle SSRF fixtures (26 annotated positives) | **0** | **23** |
| eShop, 494 real C# files (noise cost) | 0 | **9** |

Two of the nine are a webhook-URL fetcher — arguably real. The architecture is **additive**: the
existing HIGH-confidence rule is untouched, so no existing behaviour regresses, and the platform
can weight the tiers differently. This is the pattern the rest of the loop applies.

### 5.3 Correction — the systemic finding is real but it is not the largest cause

A full root-cause pass over the 53 largest fixture-gap clusters (503 missed positives on
the current ruleset) puts the parameter-source defect third, not first:

| primary cause | clusters | misses | share |
|---|--:|--:|--:|
| missing-sink | 21 | 188 | 37% |
| no-rule | 12 | 116 | 23% |
| **param-source** | 6 | 107 | 21% |
| narrowed-by-gate | 10 | 64 | 13% |
| oracle-disputed | 4 | 28 | 6% |
| **engine-limit** | **0** | **0** | **0%** |

Two things this changes. Param-source is the largest single *lever* — one edit pattern closes
58 misses — but it is structurally impossible in three languages (PHP has 0 of 90 taint rules
anchored, Ruby 2 of 60), so it concentrates where anchoring is worst and is rarely sufficient
alone. And **engine-limit is zero**: not one of the 503 needs interprocedural or cross-file
taint. Every miss in this backlog is pattern-fixable, which is more optimistic than
`COVERAGE_GAP_AUDIT.md`'s "intrafile taint ceiling" P0 framing predicts.

The same pass also found that the stale report *understated* the gap — 424 recorded against
503 actual, with four clusters materially worse (`spring-sqli` 17→57, ruby `check-sql` 5→22)
and none improved. That is consistent with `e137aea` having cost recall after the report was
generated, which the next section confirms independently.

---

## 6. Iteration 1

### 6.1 A confirmed regression, not just a ceiling

Re-running the four documented-catalogue corpora on the production engine turned up a real
regression from the same commit: **NodeGoat 6/7 → 4/7**. The two lost findings are
`allocations-dao.js:78` (MongoDB `$where` built from a template literal) and `research.js:16`
(`needle.get(url)` where `url = req.query.url + req.query.symbol`).

Neither is an engine artifact — the same rules on the semgrep engine also find nothing. Both
rules were gated on an `express` import at file scope. `allocations-dao.js` is a DAO that never
imports express; `research.js` imports `needle`. The defects are MongoDB's and needle's
respectively, so the gate was testing for a library that has nothing to do with either bug.

This is the mistake HELDOUT-VALIDATION.md §4 already recorded once — *"gating on a framework is
wrong when the defect is not framework-specific"* — caught for `jwt-in-localstorage` and
reverted there, but left in place across the rest of the pack.

I checked the gate's actual behaviour before touching it rather than trusting the diagnosis:
quote style is normalised and `import { type Request } from 'express'` **does** match, so the
gate is more permissive than reported. The real defect is narrower and confirmed — a file that
uses the sink but imports a different library is skipped.

Gates naming several libraries (`koa`/`nestjs`/`ejs`/`pug`) were left alone: those gate the
library that owns the **sink**, which is the correct use of a gate.

### 6.2 Changes landed

| # | Change | Evidence | Cost |
|---|---|---|---|
| 1 | `location.*` sources expanded to `window.`/`document.`/`self.` qualified forms, 36 sources across 16 JS/TS rules | bare `location.hash` matched only the unqualified form; probe now matches all 4 | none |
| 2 | Redundant `express` import gate removed from 4 rules whose sources already require the `(req, res)` handler shape | NodeGoat **4/7 → 6/7** | measuring |
| 3 | New `java.crypto.nonliteral-digest-algorithm` (audit tier) — algorithm chosen from a variable | OWASP hash **69% → 100%** (+40 TP) | 33 FP / 107 |
| 4 | New `java.unsafe.reflection-class-from-input` (CWE-470) — vygl had **no** rule for this CWE | Juliet CWE-470 **0 → 204 files**, 180 in `bad()` vs 60 in `good*()` | ~25% FP |
| 5 | `java-crypto.static-iv` extended to locally-bound `byte[]` arrays | Juliet CWE-329 **0 → 17 files, 0 false positives** | none |
| 6 | `spring.jdbctemplate-sqli` name-anchored receiver fallback (cross-file static field) | OWASP sqli 94% → 97% | small |
| 7 | Standard container/builder taint propagators added to **161** Java taint rules | OWASP trustbound **73% → 93%** | included below |
| 8 | `javascript.xss.script-tag-string-concat` invalid pattern repaired (`'...` → `'...'`) | rule was **silently inert on opengrep entirely**; now fires 3/3 on its fixture | none |
| 9 | `jwt-in-localstorage` ×3 `languages: [typescript]` → `+javascript` | rule was inert on every `.js` file | none |
| 10 | PHP `open-redirect` lowercase `location:` header variants | DVWA open-redirect **0/3 → 3/3** | none |

Every change passes `ingest/lint.py` (0 errors, 0 unanchored-source) and the full paired-fixture
suite (`--test --strict`: Java 288/288, JavaScript 206/206, TypeScript 132/132).

### 6.3 Regression guard — OWASP Benchmark 1.2

**Not a headline number.** 2,740 *synthetic* Java test cases, reported because a drop here would
signal breakage, and because two of the changes above were derived from its miss list and have to
be shown honestly. Both rulesets on their own production engine:

| | recall | precision | F1 | FPR | Youden | FN |
|---|--:|--:|--:|--:|--:|--:|
| vygl, iteration 0 | 92.0% | 79.9% | 0.855 | 24.7% | 0.673 | 113 |
| **vygl, iteration 1** | **98.2%** | 75.0% | 0.850 | 35.0% | 0.630 | **26** |
| Semgrep Community | 88.2% | 69.3% | 0.776 | 41.7% | 0.465 | 167 |

False negatives fell 113 → 26, against Semgrep's 167. Read this as "nothing regressed and the
generalisable fixes also help here", not as evidence the ruleset is better in production.

### 6.4 Iteration ledger

> **Superseded by §9.7.** The OWASP figures below are a synthetic regression guard, and the
> 98.2% includes a rule later removed as overfit (§7). The audit tier recorded here as "keep"
> is rejected in §9.4 on real-CVE evidence. Kept as written so the sequence of what was believed,
> and when, stays legible.

| # | Change | Tier C (OWASP) | Verdict at the time |
|---|---|--:|---|
| 0 | baseline (`6749c1b`) | 92.0% recall / 79.9% prec | — |
| 1 | fixes 1–10 above + audit-tier rules | 98.2% / 75.0% | keep → **later reverted** |

---

## 7. An overfit change, caught and reverted

One of iteration 1's changes was derived directly from OWASP Benchmark's miss list, and auditing
it is the clearest illustration of why that corpus cannot be the target.

**`java.crypto.nonliteral-digest-algorithm`** flagged `MessageDigest.getInstance($VAR)` where the
algorithm is not a string literal. OWASP's `hash` category builds every one of its 129 cases
around an algorithm name read from a properties file, so the rule recovered **40 of the 40**
misses in that category and took hash recall 69% → 100%. On the benchmark it looked like the
single best change of the iteration.

Measured on organic Java instead — 5,104 real files across Guava, commons-lang, spring-petclinic
and Shopizer — it produced **14 findings, and every one is a hash-library wrapper**, for example:

- `guava/src/com/google/common/hash/MessageDigestHashFunction.java:85` and
  `guava-tests/benchmark/.../MessageDigestCreationBenchmark.java:40`: a `MessageDigest` created from
  an algorithm name held in a variable;
- `guava/src/com/google/common/hash/MacHashFunction.java:71`: a `Mac` created the same way.

Code whose entire purpose is to take an algorithm name and return a digest. **Zero plausible true
positives on real code**, against 33 false positives on OWASP's own non-vulnerable cases. Semgrep
misses all 40 of those OWASP cases, which on reflection is the correct call, not a gap.

**The rule was removed.** The 98.2% OWASP figure above is measured without it.

What this costs and what it buys: OWASP hash recall returns to 69%, and the loop keeps a rule
inventory that means something on the code customers actually scan. The general lesson is the one
the corpus tiers now encode — **a change must be justified by a mechanism and shown on organic
code; a Tier C delta alone is not evidence.** Applied retroactively to the rest of iteration 1:

| change | derived from | generalises? |
|---|---|---|
| `location.*` qualified forms | probe on rule text | yes — no corpus involved |
| express gate removal ×4 | NodeGoat, Juice Shop | yes — gate tested for an unrelated library |
| CWE-470 unsafe reflection | Juliet | class was entirely absent; needs organic confirmation |
| `static-iv` local binding | Juliet | yes — binding an array to a local is universal |
| `jdbctemplate-sqli` name anchor | **OWASP** | partly — `jdbcTemplate` is the Spring-documented field name, but the trigger was a benchmark helper. 0 findings on organic Java: unconfirmed either way |
| propagators ×1,140 | COVERAGE_GAP_AUDIT P0 | yes — `list.add`/`map.put`/`StringBuilder.append` are language idioms |
| `script-tag-string-concat` repair | neither | yes — the rule was inert on the production engine |
| `jwt-in-localstorage` languages | DVBank Lab | yes — the rule was inert on every `.js` file |
| PHP lowercase `location:` | DVWA | yes — HTTP header names are case-insensitive |
| 395 audit-tier rules | anchoring analysis | needs organic confirmation |

Three rows are marked "needs organic confirmation" and are not claimed as wins until the Tier A
re-baseline and the real-CVE corpus report on them.

---

## 8. The real-CVE corpus

**211 CVEs from ~180 real projects**, ground truth taken from each maintainer's own fixing
commit. ~170 are marked SAST-detectable and scored; the rest are recorded with a specific reason
so the corpus documents its own scope rather than inflating its denominator.

### 8.0 Composition mirrors real-world technology usage

A corpus assembled from wherever verifiable fix commits were easiest to find is not a sample of
the code customers scan — it is a sample of advisory-database convenience. The first pass had
**zero C#, zero Ruby, zero C/C++** and over-weighted Go and PHP by 2x. Target shares were taken
from 2026 usage rankings (Stack Overflow 2025, GitHub Octoverse 2025, TIOBE) and the corpus was
collected up to them:

| ecosystem | entries | scorable | corpus % | target % |
|---|--:|--:|--:|--:|
| javascript / typescript | 56 | 44 | 26% | 28% |
| python | 52 | 41 | 25% | 24% |
| java | 29 | 23 | 14% | 14% |
| csharp | 19 | 14 | 9% | 9% |
| php | 16 | 15 | 8% | 8% |
| go | 17 | 14 | 8% | 7% |
| c / c++ | 9 | 7 | 4% | 4% |
| ruby | 8 | 7 | 4% | 3% |
| kotlin / rust / scala / swift / solidity | 6 | 4 | 3% | 3% |

Nothing is off target by more than a point. Over-collected ecosystems were **not** pruned —
discarding verified ground truth to hit a ratio is worse than keeping it — so `score_cve.py`
additionally reports a **usage-weighted recall**: each ecosystem contributes its target weight
regardless of how many entries it actually yielded. If C/C++ produces 7 verifiable entries instead
of 8, it still contributes exactly 4% of the headline rather than 4% of the count.

### 8.1 Verification, and two traps it caught

Neither corpus half was allowed to assert a line from a CVE description. Every annotated line was
re-fetched from the actual `vuln_commit` and asserted to contain the expected pre-fix expression.
That check earned its keep twice:

- **Merge commits hand back the wrong parent.** GitHub's `/commits/<sha>.atom` feed orders parents
  by commit date, so for a merge it returns the *second* parent — the fix branch, already patched.
  Three entries (jinja2, setuptools, snipe-it) were wrong until re-derived from first parents.
- **Hunk arithmetic against the wrong file** put four line numbers on the wrong call sites in one
  Go entry (CVE-2026-0636).

Both failure modes produce an entry that no rule can ever match. They would have scored as silent
false negatives and been indistinguishable from real detection gaps — which is precisely how a
benchmark quietly stops measuring what it claims to.

### 8.2 What was deliberately excluded

~73 further candidates were reviewed and dropped rather than guessed at. The dominant reason, by a
wide margin: **the fix adds a guard, an opt-in or an allowlist entry and never touches a sink**, so
there is no line to annotate. Those cases are also ones where a pattern rule fires identically
before and after the fix, so including them would have manufactured permanent false negatives that
no rule change could fix. Others were multi-CVE release commits too noisy to attribute, fixes whose
vulnerable expression lives in a template rather than in code, and advisories whose referenced
commit is a version bump or a docs change.

### 8.3 Known shape limits

- **No hardcoded-secret (CWE-798) entries in Java or Go.** The reviewed-advisory window produced
  none; the single Go candidate was a boilerplate repo with the secret in a `.env` file.
- **Go is path-traversal-heavy** — 8 of 17. Go advisories in this window are dominated by traversal
  and by allowlist-completeness SSRF fixes, and the latter were honestly undetectable. Per-class Go
  numbers outside traversal are thin.
- **XXE and unsafe reflection have no Go counterpart**, which is a property of the language.
- Java/Go entries cluster in 2026-03 → 2026-09, where verifiable-commit density is highest.
- **One lenient case:** if a fix renames or deletes the vulnerable file, the post-fix specificity
  check cannot run and the entry takes full credit. One entry (CVE-2024-9701) is in this state.

### 8.4 Why scanning is per-file

`score_cve.py` scans only the annotated files, not the whole repository. The production engine runs
intrafile taint, so the file is exactly what it can see; scanning whole trees for a one-line ground
truth would cost hours and add no signal. This also makes the corpus cheap to hold on disk —
sparse checkout of just the annotated paths is **1.6 MB per CVE pair** instead of tens of MB.


---

## 9. Iteration 1, measured on real vulnerabilities

The definitive run: both rulesets over the distribution-matched real-CVE corpus, each on its own
production engine, scored by `benchmark/score_cve.py`.

### 9.1 Headline

| | discriminating recall | alert recall | shape-matches |
|---|--:|--:|--:|
| **vygl-rules** | **18/168 (11%)** | 67/168 (40%) | 49 |
| **Semgrep Community** | **10/168 (6%)** | 31/168 (18%) | 21 |

**Usage-weighted: vygl 11% vs Semgrep 6%**, covering 100% of the target weight — the margin is
not an artefact of over-collecting any one ecosystem.

Two numbers, because they answer different questions and quoting only one is misleading:

- **Alert recall** — the scanner reports the vulnerable line at the vulnerable commit. It would
  have put the bug in front of a developer. A rule that also fires after the fix still did that;
  that is a precision problem, not a recall failure. vygl **40%** vs Semgrep **18%**.
- **Discriminating recall** — reports it before the fix *and is quiet after*. The finding carries
  information about the defect rather than about the shape of the code. vygl **11%** vs **6%**.

For a recall-first product with an LLM verifier downstream, alert recall is arguably the operative
metric — sorting shape-matches out is precisely the verifier's job. For judging rule quality,
discriminating recall is the honest one, and it is the measurement that exposed the overfit hash
rule in §7. **vygl leads on both, by a similar ratio.**

### 9.2 Per ecosystem

| ecosystem | vygl | semgrep | corpus share |
|---|--:|--:|--:|
| javascript / typescript | 3/44 | 2/44 | 26% |
| python | 5/41 | 5/41 | 24% |
| java | 2/23 | **0/23** | 14% |
| csharp | 2/13 | 1/13 | 8% |
| php | 2/15 | 2/15 | 9% |
| go | 1/14 | **0/14** | 8% |
| c / c++ | 2/7 | **0/7** | 4% |
| ruby | 1/7 | **0/7** | 4% |
| kotlin/rust/scala/swift/solidity | 0/4 | 0/4 | 2% |

vygl wins java, go, c/c++, ruby and csharp outright, ties python, and is level on javascript.

### 9.3 Per class — where the ruleset is blind

| class | vygl | semgrep | | class | vygl | semgrep |
|---|--:|--:|---|---|--:|--:|
| path-traversal | **1/30** | 0/30 | | deserialization | 2/11 | 2/11 |
| sql-injection | 2/18 | 1/18 | | prototype-pollution | **0/6** | 1/6 |
| command-injection | 2/16 | 2/16 | | buffer-overflow | 2/5 | 0/5 |
| **xss** | **0/16** | **0/16** | | unsafe-reflection | **0/4** | 0/4 |
| code-injection | 4/14 | 2/14 | | hardcoded-secret | **0/4** | 0/4 |
| xxe | 1/12 | 0/12 | | template-injection | **0/4** | 0/4 |
| ssrf | **0/12** | 1/12 | | zip-slip / ldap-injection | 0/3, 0/3 | 0/3, 0/3 |

`xss 0/16` and `path-traversal 1/30` are the two largest blocks, and between them account for
roughly a third of the corpus.

### 9.4 The audit tier is dead — ablation

| | caught | flagged-at-vuln | shape-matches |
|---|--:|--:|--:|
| full ruleset (395 audit companions) | 18 | 67 | 49 |
| **tier-1 only** | **19** | 42 | 23 |

**395 generated rules contribute a net −1 catch and +25 flagged findings, every one of them a
shape-match**, on top of the 8.1x organic volume increase measured in §6. The hypothesis in §5 —
that the parameter-source blind spot was costing real recall — is **rejected on real code**.

One caveat that changes the *reason* but not the verdict: the specificity check is per
`file + CWE-family`, not per rule, so an audit rule firing at the fix commit can cancel a tier-1
rule's legitimate catch. Per-rule scoring would likely show the audit tier as roughly neutral
rather than −1. The robust finding stands: **no net real detections, 26 extra shape-matches,
8x the noise.**

The split by ecosystem is mixed and worth recording: audit rules caught **+3 in JavaScript** but
cost **−3 in Python**, −1 Go, −1 SSRF and −2 deserialization.

**Action: revert all 395.**

### 9.5 The worst single finding

**vygl's hand-written JavaScript rules catch 0 of 44 real JavaScript CVEs.** The three the full
ruleset scores come entirely from generated audit companions. JavaScript is the largest
real-world ecosystem and 26% of this corpus.

### 9.6 What the worklist says the work actually is

150 of 168 entries were not properly caught. `benchmark/score_cve.py --worklist` splits them by
whether a rule of the right CWE family reached the file at all, because those are different jobs:

Counted across all 150: **79 (53%)** had a right-CWE rule fire somewhere in the file; **71 (47%)**
had none reach the file at all, and **41** got no vygl finding whatsoever. The split is close to
even, not lopsided.

- **Pattern misses the construct — 53%.** Typical entry — Go path traversal in
  `kernel/server/serve.go`: `filePath = filepath.Join(util.SnippetsPath, filePath); c.File(filePath)`.
  vygl fired **26 findings from 12 rules** in that file, **six of them right-CWE path-traversal
  rules**, and none on the vulnerable line. The class is covered, many rules fire, they all miss
  the sink. This is why finding volume and recall have decoupled so completely.
- **No rule of the class reaches the file at all — 47%** — e.g. `CVE-2026-52813`,
  `filepath.Join(conf.Repository.Root, strings.ToLower(user))`, where `same_cwe_in_file` is empty.
  41 of these produced *no vygl finding of any kind* in the file.

The first kind is a pattern-precision problem that adding rules cannot fix. The second is genuine
coverage. **Both are roughly half the backlog**, so iteration 2 needs both kinds of work — an
earlier draft of this section claimed precision dominated, which the count does not support.

### 9.7 Revised ledger

| # | Change | organic coverage | organic volume | real CVEs | verdict |
|---|---|--:|--:|--:|---|
| 0 | baseline `6749c1b` | 28.8% | 5,697 | — | — |
| 1a | 10 targeted rule fixes | — | — | — | **keep** |
| 1b | propagators on 1,140 taint rules | — | — | — | **keep** |
| 1c | `nonliteral-digest-algorithm` | — | — | 0 real TPs | **reverted** (§7) |
| 1d | 395 audit-tier companions | +11.3 pt | **8.1x** | **−1** | **revert** |
| | vygl after 1a+1b (tier-1 only) | — | — | **19/168 (11%)** | vs Semgrep 10/168 (6%) |

### 9.8 What this says about the synthetic corpora

Same ruleset, same day:

| corpus | vygl | semgrep | kind |
|---|--:|--:|---|
| OWASP Benchmark 1.2 | ~95% | 88% | synthetic |
| NIST Juliet (slice) | 24% | 20% | synthetic |
| documented-catalogue apps | 57-77% | 24-62% | curated, real code |
| **real CVEs** | **11%** | **6%** | **organic** |

An order of magnitude between the synthetic suites and real vulnerabilities. The **ranking** is
stable across all four — vygl leads everywhere — but the **absolute level** is not remotely
transferable, and any recall claim that cites OWASP without citing this corpus is overstating the
product by roughly 9x.

---

## 10. Where the loop stands against its own stopping rule

§1 set the plateau condition: stop when the marginal gain per iteration falls below engine noise.
Iteration 1 is nowhere near it — but not in the direction the rule anticipated.

**What iteration 1 actually established.** Three of its four change classes survive contact with
real vulnerabilities: the targeted rule repairs (two rules that were silently inert on the
production engine, one reverted framework gate, several narrow pattern fixes), the propagator
programme across 1,140 taint rules, and the measurement apparatus itself. One class — the 395
generated audit companions, the largest single change by volume — is rejected.

**Adding rules indiscriminately is not the lever** — the audit tier was 395 new rules for +11.3 pt
organic coverage, −1 real CVE and 8.1x volume. But the worklist count (§9.6) does **not** support
the stronger claim that coverage is adequate and only precision is lacking: 47% of misses have no
right-CWE rule reaching the file at all, and 41 files produce no vygl finding whatsoever. Iteration 2
needs both kinds of work in roughly equal measure, targeted by the worklist rather than generated
in bulk.

**Priority order, by missed-CVE volume:**

1. **path-traversal, 29 missed of 30.** Largest single block, spread across every ecosystem. Most
   misses have multiple right-CWE rules firing in the same file.
2. **JavaScript as a whole, 41 missed of 44** — 0/44 from hand-written rules. The largest
   real-world ecosystem, and the ruleset does not detect real bugs in it.
3. **xss, 16 missed of 16.** Neither ruleset catches any; worth checking how many are genuinely
   intrafile-reachable before investing.
4. **command-injection 14/16 and sql-injection 16/18** — classes with mature rule packs that still
   miss five out of six real instances.

**The gate for iteration 2**, tightened by what §7 and §9.4 cost: a change ships only if it
improves discriminating recall on the real-CVE corpus without increasing organic finding volume
disproportionately. A Tier C (OWASP/Juliet) delta is not evidence. A fixture passing is not
evidence. Both were satisfied by changes that turned out to be worthless or negative on real code.

---

## 11. Corrections to §9, and the measured ceiling

Two measurement defects were found in `score_cve.py` after §9 was written. Both understated the
ruleset, and one of them drove a wrong recommendation.

### 11.1 Specificity was checked per file, not per rule

§9 credited a catch only if **no** rule of the CWE family fired on the fixed file. So an unrelated
rule firing after the fix could cancel a *different* rule's legitimate detection. Checking whether
**the rule that found the bug** goes quiet on the fix is the defensible question:

| | per-RULE | per-FILE | alert |
|---|--:|--:|--:|
| vygl | **29/168 (17%)** | 18 (11%) | 67 (40%) |
| Semgrep CE | 14/168 (8%) | 10 (6%) | 31 (18%) |

This reversed the audit-tier verdict recorded in §9.4: **+4 caught, not −1** — all four in
JavaScript, taking it 0/44 → 4/44. The "revert all 395" recommendation was wrong and was withdrawn.

### 11.2 The CWE family map was incomplete

16 entries carried a CWE with no family entry, so a rule tagging a sibling CWE scored as a miss.
Caught by hand-checking libarchive **CVE-2025-64031**, where `insecure-api-strcpy-strcat` fires on
the vulnerable line (CWE-676/120/787), is silent on the fix — a clean catch — and was counted as a
miss because the advisory says CWE-122. Memory-corruption (119-127/787/788/676/805), 470, 1336,
917, 134, 1333 and 338 families were added.

After the fix: **vygl 31/168 (18%) vs Semgrep 18/168 (11%)**. Semgrep gained more than vygl
(14→18 vs 29→31), which is the right direction for removing a bias that penalised both.

### 11.3 Audit tier: trimmed, not reverted

Per-ecosystem the audit tier earned its keep only in JavaScript. Python's 16,447 audit findings and
Go's 3,089 bought **zero** additional CVE catches. The 95 Python and 64 Go audit rules were deleted:

| | before | after |
|---|--:|--:|
| CVE recall (per-rule) | 31 (18%) | **32 (19%)** |
| CVE recall (per-file) | 18 (11%) | **21 (12%)** |
| organic findings | 46,296 | **27,620** |
| organic oracle coverage | 40.1% | 30.2% |

**Recall went up while 18,676 findings disappeared.** Those rules were not merely noisy — they were
cancelling real tier-1 detections by firing on fixed code. Final: **vygl 19% vs Semgrep 11%.**

The organic coverage drop (40.1% → 30.2%) is the cost, and it is worth stating plainly that this
metric and the CVE metric disagree: chasing Semgrep's findings on real code rewards exactly the
bulk-generated rules that real vulnerabilities show to be worthless. **Where they disagree, the CVE
corpus wins** — it has ground truth; the organic differential has only an oracle running ~11%
precision.

### 11.4 TP / FP / precision / recall / F1

The pre-fix/post-fix design supports a genuine labelled binary task that a one-sided corpus cannot:
each CVE contributes **one positive sample** (the file at the vulnerable commit, defect present at a
known line) and **one negative sample** (the same file after the fix, defect provably absent).
336 samples, both rulesets on their own engine:

| | TP | FN | FP | TN | recall | precision | F1 | FPR | accuracy |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **vygl-rules** | 65 | 103 | 66 | 102 | **38.7%** | 49.6% | **43.5%** | 39.3% | 49.7% |
| **Semgrep CE** | 39 | 129 | 31 | 137 | 23.2% | **55.7%** | 32.8% | **18.5%** | 52.4% |

vygl finds **1.7x** as many real vulnerabilities (65 vs 39) at 6 pt lower precision, for a **+10.7 pt
F1**. Semgrep is the more conservative tool: half the false positives and half the true positives.
That is the recall-first trade working as designed, and it is the first time in this document the
trade can be quantified against ground truth.

**What this precision is not.** It measures whether the tool can distinguish vulnerable from fixed
*for this defect class*. It is not a general false-positive rate: findings elsewhere in the
vulnerable file are unadjudicated, not known-false, and are excluded from both columns. For
production noise, §11.3's organic volume is the number.

### 11.5 The ceiling, measured

A stratified 25-entry sample of the 150 misses, classified by reading the vulnerable source:

| bucket | n | meaning |
|---|--:|---|
| **R1** intrafile-reachable | **10 (40%)** | source and sink in one file — rule work fixes these |
| **R2** source arrives as a parameter | **11 (44%)** | the caller is in another file; engine cannot reach |
| **R4** not a dataflow bug | 4 (16%) | missing guard, wrong escape table, absent hardening call |
| R3 cross-file / R5 semantics | 0 | — |

R1 is **20% strict** (source the ruleset already names) to **40% generous**. R3 reads as zero for a
structural reason worth recording: ground truth is annotated at the **fix**, and fixes land at the
sink, so the file always contains the sink and a cross-file bug surfaces as R2, not R3. **The 11 R2s
are the cross-file cases seen from the sink side.**

**This is two stacked ceilings, roughly 40/60.** Rule work is genuinely available — 47% of the full
backlog has no right-CWE rule reaching the file at all, and four sampled entries are textbook
request-object→sink chains with no vygl rule. Realistic target: **20-25%, capped near 30%.**
Above that is not rule work: 44% of misses are library sinks (`serialize(obj)`,
`deserialize(byte[] b)`, `capture3(cmd)`) whose attacker-controlled input is by definition the
caller's, in another file. The only intrafile answer to those is an audit-tier pattern that fires on
every such sink — which is what §11.3 just deleted for being unusable. Passing ~30% needs cross-file
taint or a caller-side entry-point index.

One encouraging detail: **22 of the 25 sampled sinks are matchable by a pure pattern rule**, no
taint required. The gap is not expressiveness.

---

## 12. The LLM verifier, measured against real vulnerabilities

The recall-first design rests on a downstream LLM verifier recovering the precision the
ruleset trades away. That claim had only ever been tested on OWASP Benchmark (synthetic) and
on production telemetry whose verdicts were never adjudicated —
[HELDOUT-VALIDATION.md](HELDOUT-VALIDATION.md) §2.2 reported it clearing 86% of false positives
while keeping 93% of true positives. The real-CVE corpus can test it against ground truth,
because "cleared a false positive" and "lost a real bug" are both checkable against the
maintainer's own fix.

**Setup.** `glm-5.3-flash` via Z.ai, 793 findings (194 on vulnerable files, 599 on fixed files),
0 errors, verdicts 168 true_positive / 529 false_positive / 96 uncertain. `uncertain` counts as
kept — the recall-preserving reading, and what the platform does.

### 12.1 It makes the system worse

| | TP | FN | FP | TN | recall | precision | F1 |
|---|--:|--:|--:|--:|--:|--:|--:|
| vygl raw | 65 | 103 | 67 | 101 | **38.7%** | 49.2% | **43.3%** |
| **vygl + verifier** | 49 | 119 | 36 | 132 | 29.2% | **57.6%** | **38.7%** |
| Semgrep raw | 39 | 129 | 31 | 137 | 23.2% | 55.7% | 32.8% |

**31 post-fix false positives cleared, 16 real detections destroyed** — one true positive lost
for every two false positives removed. Precision +8.4 pt, recall −9.5 pt, **F1 −4.6 pt**.
Verified vygl still beats raw Semgrep, but by less than raw vygl does.

This contradicts the 86%/93% figure, and the difference is what "true positive" meant. There,
ground truth was manual review of findings the tool produced — an adjudicator looking at the
same evidence the verifier had. Here it is the maintainer's fix for a real CVE. **Against real
vulnerabilities the verifier discards roughly a quarter of them.**

### 12.2 Root cause: the verifier inherits the engine's blind spot

59 findings on vulnerable files were rejected. Reading the model's own reasoning, they are not
random errors — they concentrate in four patterns, and the first dominates:

**RC1 — caller-unknown is treated as evidence of safety.** The verifier is handed the same
single file the scanner saw. When the sink sits in a library or SDK, it reasons that the input is
caller-supplied and therefore not attacker-controlled:

> *SharpCompress CVE-2026-44788 (zip-slip):* "This is a public library extension method;
> destinationDirectory is a caller-supplied…"
> *Prompty.Core CVE-2026-53598 (path traversal):* "This is a client-side SDK library — the source
> is not an HTTP request input."

Both are real, patched CVEs. This is **the same structural gap as intrafile taint** (§11.5's R2
bucket, 44% of misses): the callers are in another file, so "is this reachable from untrusted
input?" is unanswerable from the context given — and the verifier answers *no* by default. It is
a context-design flaw, not a model capability flaw.

**RC2 — second-order taint dismissed as internal data.** Apache NiFi CVE-2026-44913: "the
interpolated values come from MySQL binlog/table metadata of the connected source database."
new-api CVE-2026-33655: the request parameter is a lookup key and "ImageUrl [is] a field stored
on that data record." Stored and second-order taint is read as trusted.

**RC3 — framework-safe-default claims asserted without version evidence.** AutoUpdater.NET
CVE-2019-20627: "XmlDocument.XmlResolver defaults to null in .NET Framework 4.5.2 and later." A
defensible general statement, and wrong here — the maintainer shipped a fix.

**RC4 — manual bounds arithmetic.** indi CVE-2026-71979: the model computed the maximum `sprintf`
output and concluded it fits the buffer. It does not.

### 12.3 One fix, measured: gate on confidence

44 of the 59 failures carry `confidence: medium`, only 15 `high`. The deployed policy drops a
finding on **any** `false_positive` verdict regardless of confidence. Requiring high confidence
before discarding:

| policy | TP | FP | recall | precision | F1 |
|---|--:|--:|--:|--:|--:|
| raw ruleset | 65 | 67 | 38.7% | 49.2% | 43.3% |
| drop any `false_positive` (**deployed**) | 49 | 36 | 29.2% | 57.6% | **38.7%** |
| **drop only high-confidence `false_positive`** | 61 | 47 | 36.3% | 56.5% | **44.2%** |

**That single change turns the verifier from net-negative (−4.6 F1) to net-positive (+0.9 F1)** —
it keeps 61 of 65 real detections instead of 49, while still clearing 20 false positives. It is a
one-line policy change, not a model swap.

### 12.4 What the verifier needs

1. **Ship the confidence gate.** Measured above, and the only change here with evidence behind it.
2. **Give the verifier caller context.** RC1 is the largest failure class and is not fixable by
   prompting — the model is being asked a question the context cannot answer. A caller-side
   entry-point index would serve both the verifier and the engine ceiling in §11.5.
3. **Teach it that stored and second-order data are still tainted** (RC2).
4. **Re-run on a stronger model.** `glm-5.3-flash` is the cheapest tier. This result is one model
   on one corpus and should not be generalised to "LLM verification does not work".

### 12.5 Caveats

- One model, one corpus, one run. No repeat-run variance measured.
- `uncertain` counted as kept; counting it as dropped would make the deployed policy worse still.
- The run used the `VYGL_AI_DISABLE_THINKING=1` accommodation, so the request body is **not**
  byte-identical to the platform's — `glm-5.3-flash` returns empty `content` otherwise, spending
  its whole completion budget on reasoning tokens.
- `make verify-fidelity` has **3 pre-existing failures** (confirmed by stashing all changes), so
  the harness's byte-identity claim is currently unproven and wants a separate look.
- Precision here is vulnerable-vs-fixed discrimination for the annotated defect class, not a
  general false-positive rate.

---

## 13. Improving the verifier

### 13.1 Before — the baseline being improved on

`glm-5.3-flash`, stock platform prompt, 793 findings over 168 scorable CVEs. Policies are a
layer over the *same* verdicts, so no extra model calls are needed to compare them:

| policy | TP | FN | FP | TN | recall | precision | F1 |
|---|--:|--:|--:|--:|--:|--:|--:|
| raw (verifier off) | 65 | 103 | 67 | 101 | 38.7% | 49.2% | **43.3%** |
| **drop any `false_positive`** (deployed) | 49 | 119 | 36 | 132 | 29.2% | 57.6% | **38.7%** |
| drop FP unless low confidence | 49 | 119 | 36 | 132 | 29.2% | 57.6% | 38.7% |
| drop only high-confidence FP | 61 | 107 | 47 | 121 | 36.3% | 56.5% | **44.2%** |

Verdict/confidence distribution: `false_positive` 277 medium + 252 high, `true_positive`
131 medium + 37 high, `uncertain` 57 low + 39 medium.

Two things stand out before any change is made. **No `false_positive` verdict carries low
confidence**, which is why the middle policy is identical to the deployed one — the model is
never diffident when discarding. And the deployed policy is the *only* configuration that
scores worse than switching the verifier off entirely.

### 13.2 The intervention

Root causes RC1–RC4 (§12.2) are addressed through `custom_instructions`, the platform's own
per-org extension point, so this is a configuration change an operator could actually ship — not
a fork of the verifier. The vendored prompt builder appends it under `## Additional Instructions`.

The stock prompt is itself the source of RC1. It instructs:

> **Data flow**: Does untrusted input reach the vulnerable sink? Trace source to sink
> **within the visible code**.

Given one file and a library sink, tracing "within the visible code" finds no untrusted source,
and the model concludes there is none. The added instructions invert that default:

- **Absence of a visible source is not evidence of safety.** A vulnerability in a library is
  still a vulnerability; the attacker controls what the caller passes. `false_positive` requires
  pointing at a concrete mitigation *in the code shown* — "I cannot see the caller" is not one.
- **Stored and second-order data is still untrusted** — database reads, archive entries, queue
  messages, metadata from a connected system.
- **No framework-safe-default claims without version evidence** visible in the file.
- **No manual buffer arithmetic**; an unbounded copy into a fixed-size destination is a true
  positive absent an explicit length check.
- **Confidence discipline** — `high` only when the evidence is visible, because high-confidence
  `false_positive` verdicts are acted on automatically.

The last item is the one that makes the policy layer work: the confidence gate in §13.1 only
helps if confidence tracks evidence, and in the baseline it does not.

### 13.3 After — measured

> **WITHDRAWN — see §15.** The headline of this section, that a confidence gate makes the verifier
> net-helpful (+0.9 F1), did not replicate when the corpus was doubled: at n=319 the same gate
> scores −0.8 against the raw ruleset. The section is kept as written because the *relative*
> findings below (instructions dominate the deployed policy; the interventions do not stack;
> citation policies fail) did replicate. The recommendation to ship did not.

Every row below is the same 793 findings over the same 168 CVEs, so the comparison is exact.
Policies are a layer over the verdicts, so a policy change costs no extra model calls.

| # | configuration | TP | FP | recall | precision | **F1** |
|---|---|--:|--:|--:|--:|--:|
| 0 | raw ruleset, verifier off | 65 | 67 | 38.7% | 49.2% | 43.3% |
| 1 | **BEFORE** — stock prompt, deployed policy | 49 | 36 | 29.2% | 57.6% | **38.7%** |
| 2 | root-cause instructions, deployed policy | 53 | 33 | 31.5% | 61.6% | **41.7%** |
| 3 | stock prompt + confidence gate | 61 | 47 | 36.3% | 56.5% | **44.2%** |
| 4 | instructions + confidence gate | 62 | 53 | 36.9% | 53.9% | 43.8% |
| 5 | two-run ensemble (both FP, either high-conf) | 61 | 45 | 36.3% | 57.5% | **44.5%** |

**The verifier goes from net-harmful to net-helpful: −4.6 F1 → +0.9 F1** against the raw ruleset.

**What worked.**

- **The root-cause instructions dominate the deployed policy** (row 2 vs 1): +3.0 F1, and better
  on *both* columns — 53 true positives kept instead of 49, 33 false positives instead of 36.
  Telling the model that an invisible caller is not a mitigation moved exactly what RC1 predicted.
- **Confidence gating is the bigger lever** (row 3 vs 1): +5.5 F1, and it is one line of policy.

**What did not.**

- **They do not stack** (row 4). Combined scores *below* gating alone. Both interventions work by
  discarding less, so they are substitutes, not complements.
- **Requiring the model to cite a mitigation** before honouring a discard — six variants keying on
  mitigation vocabulary (parameterise / escape / allow-list / bounds check) and on
  assumption vocabulary (caller-supplied / library / internal) — all scored 40.4–43.2%, below
  plain gating. The reasoning text is not a reliable evidence signal.
- **Ensemble** (row 5) is the numerical best at 44.5%, but costs 2x the LLM calls for +0.3 F1 over
  row 3. Not worth it.

**Recommendation at the time: ship row 3.** ~~It is the largest single gain, costs nothing, and
needs no prompt change.~~ **Withdrawn — see §15.** The gain did not survive n=319. The gate remains
the best configuration *if the verifier runs*, but no configuration beats not running it. Ship the instructions too if the deployed policy cannot
be changed (row 2 beats row 1 by 3.0 without touching policy).

### 13.4 The headroom, and why it is not bigger

A perfect verifier on this corpus would clear all 67 false positives and keep all 65 true
positives: precision 100%, recall 38.7%, **F1 55.8%**. Best measured is 44.5%, so roughly **8% of
the available headroom** was captured.

The rest is not a prompt problem. §12.2's RC1 is that the verifier is asked whether a library sink
is reachable from untrusted input, from a context that does not contain the answer. Instructions
can stop it *assuming safety* — and the measurement shows they do — but they cannot supply the
caller. **This is the same ceiling as §11.5**: 44% of misses are library sinks whose attacker
control lives in another file. The engine and the verifier are blind in the same place, for the
same reason, and a caller-side entry-point index would lift both.

### 13.5 glm-5.3 could not be measured

The stronger model was attempted as a control and **did not complete**: 225 of 793 findings after
2h25m, with 30 seconds of CPU. The endpoint was healthy throughout (3.2s probe). glm-5.3 takes
~21s per call alone, and under concurrency it exceeds the **vendored 60s HTTP timeout**, which
then triggers eight retries with backoff.

That is the same 60s ceiling that made `glm-5.3-flash` look hung (§12.5), reached by a different
route — latency rather than empty responses. **The harness cannot currently evaluate any model
slower than ~60s per call**, which excludes most reasoning-tier models. Raising that timeout means
touching vendored code, so it needs a deliberate decision about what "byte-faithful" is protecting.
Until then the results here are for `glm-5.3-flash` only, and whether a stronger model clears RC1
is **untested**.


---

## 14. Final results — corpus doubled to n=319

§8's corpus was expanded from 211 entries to **401 (319 scorable)** because the key metric sat at
p=0.03 — real, but thin enough that it could have been sampling noise. Composition still lands
exactly on the real-world usage targets, and the 2026 skew is cut from 52% to 32%.

### 14.1 The doubling confirmed the result rather than moving it

| | n=168 | **n=319** | Semgrep n=319 |
|---|--:|--:|--:|
| discriminating recall | 19.0% | **21.0%** (67) | 12.5% (40) |
| TP recall | 38.7% | **37.9%** (121) | 22.9% (73) |
| precision | 49.2% | **53.3%** | 56.6% |
| **F1** | 43.3% | **44.3%** | **32.6%** |
| usage-weighted recall | 18% | **20%** | 12% |

Every figure landed within ~2 points of the smaller run, on a corpus with nearly twice the entries
and a very different year mix. **The marginal result became solid**: discriminating recall
p=0.032 → **p=0.004**, TP recall p=0.002 → **p=0.00004**.

Full confusion matrix at n=319 — TP 121 / FN 198 / FP 106 / TN 213 for vygl, against
TP 73 / FN 246 / FP 56 / TN 263 for Semgrep. vygl finds **1.66x as many real vulnerabilities** at
3.3 pt lower precision, for **+11.7 pt F1**.

### 14.2 Where the margin comes from

vygl wins **Java 6–1, Go 5–1, C/C++ 5–1, PHP 5–2, C# 3–1, Ruby 2–1**. Python is nearly tied
(33–29) and is the one ecosystem where Semgrep is genuinely competitive. Semgrep beats vygl on
exactly two classes: **template-injection 5/7 vs 3/7** and **prototype-pollution 1/11 vs 0/11**.

### 14.3 What neither tool can do

| class | corpus | vygl | Semgrep |
|---|--:|--:|--:|
| path-traversal | 45 | 3 | **0** |
| xss | 25 | 1 | 1 |
| redos | 19 | 1 | 0 |
| prototype-pollution | 11 | 0 | 1 |
| unsafe-reflection | 6 | 0 | 0 |
| hardcoded-secret | 6 | 0 | 0 |
| ldap-injection | 3 | 0 | 0 |

**Path traversal and XSS are the two largest classes in the corpus — 70 of 319 entries — and
neither tool meaningfully detects either.** That reframes the headline: vygl is decisively better
than Semgrep Community, and both miss roughly four-fifths of real vulnerabilities, concentrated in
the classes a SAST tool is most expected to catch.

### 14.4 Four measurement bugs, all in the same direction

Expanding the corpus surfaced four defects in the scorer, every one of which **removed entries from
the denominator without reporting a miss** — so each made the ruleset look better than it was:

1. `.mts`/`.cts` unmapped — an entry's only annotated file silently skipped.
2. New corpus names unregistered — entries would have fallen into the `other` bucket and distorted
   the usage weighting.
3. `confusion()` never received the language-batch prefetch — one engine invocation per file,
   ~3 files/minute, which reads as a hang rather than an error.
4. `--confusion` returned before `score()` — asking for both reports silently produced only the
   matrix, with no recall or per-class breakdown.

Earlier rounds found the same shape twice more (missing `.kt`/`.rs`/`.scala`/`.swift`; an
unversioned cache key that would have replayed pre-change findings after a rule edit). **Six
silent-skip defects, all flattering.** Any future discrepancy in these numbers should be checked
against this list before the corpus is blamed.


---

## 15. The verifier improvement did not replicate — §13.3 is withdrawn

§13.3 reported that a confidence gate took the verifier from net-harmful (−4.6 F1) to net-helpful
(+0.9 F1). **Re-run on the doubled corpus, that result reverses.**

| policy | TP | FN | FP | TN | recall | precision | **F1** |
|---|--:|--:|--:|--:|--:|--:|--:|
| raw ruleset, verifier off | 121 | 198 | 106 | 213 | 37.9% | 53.3% | **44.3%** |
| deployed (drop any `false_positive`) | 101 | 218 | 70 | 249 | 31.7% | 59.1% | **41.2%** |
| **confidence gate** (drop only high-conf FP) | 113 | 206 | 88 | 231 | 35.4% | 56.2% | **43.5%** |

`glm-5.3-flash` with the §13.2 root-cause instructions, 1,213 findings, 319 scorable CVEs,
0 errors. Verdicts: 451 true_positive / 594 false_positive / 167 uncertain.

**At n=168 the gate scored 44.2% against raw 43.3% (+0.9). At n=319 it scores 43.5% against raw
44.3% (−0.8).** The sign flipped. That +0.9 was inside sampling noise and should not have been
reported as a result; it was a single-digit difference on 168 paired samples, and §13.3 presented
it as a recommendation to ship.

### 15.1 What does survive

The gate still **roughly halves the damage**, and that part replicates:

| | F1 cost vs raw | real detections destroyed per FP cleared |
|---|--:|--:|
| deployed policy | **−3.1** | 20 lost / 36 cleared = **0.56** |
| confidence gate | **−0.8** | 8 lost / 18 cleared = **0.44** |

So the gate is still the right configuration *if the verifier runs at all* — it is strictly better
than the deployed policy on both F1 and the loss ratio. What is no longer supportable is the claim
that it makes the verifier worth running. **On the larger corpus no verifier configuration beats
switching it off.**

### 15.2 One control not run

The n=168 winner was *stock prompt + gate* (44.2%); what was re-run here is *instructions + gate*,
because the instructions dominated on the deployed policy. At n=168 instructions+gate was 43.8% vs
raw 43.3% — also marginally positive, and also now negative at n=319. Both variants have therefore
degraded relative to raw on the larger sample, but stock+gate was **not** directly re-measured at
n=319. That control is outstanding.

### 15.3 What this changes

Nothing about the diagnosis in §12.2, and it strengthens the conclusion in §13.4. RC1 — the
verifier is asked whether a library sink is reachable from a context that does not contain the
answer — is not a prompt problem, and the larger sample says it is not a policy problem either.
Instructions measurably changed the model's behaviour in the intended direction (§13.3, +3.0 F1 on
the deployed policy, better on both columns), and it still was not enough.

**The verifier should not ship on this evidence.** The fix is caller context: the same gap that
caps the engine at ~30% in §11.5. Until a caller-side entry-point index exists, an LLM handed one
file will keep defaulting to "not attacker-controlled", and every policy layer built on top of that
is arithmetic on a broken signal.

### 15.4 Methodological note

This is the second time in this work that a result computed on n=168 failed to survive n=319 — the
first being the four silent-skip scorer bugs (§14.4), which moved numbers in the flattering
direction. Both point the same way: **single-corpus, single-run differences of a few points are not
results.** The ruleset comparison survived doubling because its effect is large (+11.7 F1, p=0.004).
The verifier improvement did not, because it never was.

## 16. Held-out test, a scorer correction, and the verifier with a second model (Nov 2026)

Full record: [`PRECISION-AUDIT.md`](PRECISION-AUDIT.md). Summary of what it changes here.
Names used below: **Vygl Sense** = vygl-rules 0.4.1 (`3c961c8`), the ruleset of §14; **Vygl Focus** =
the ruleset after the November 2026 audit (`14fd961`).

### 16.1 The first test on CVEs nobody had examined

Every figure in §8–§15 is development evidence: the corpus was read during rule work. In
November 2026 the ruleset was frozen and 252 CVEs were then drawn from 16,406 public
advisories (seed fixed beforehand; every CVE and repository of the development corpus
excluded; one CVE per repository; no selection by vulnerability class; ground truth by two
independent model labellers, kappa 0.91, scoring only cases both accept).

| | TP | FP | precision | recall | F1 | credited |
|---|--:|--:|--:|--:|--:|--:|
| Vygl Sense | 75 | 50 | 60.0% | 31.8% | 0.416 | 31 |
| Vygl Focus (`14fd961`) | 72 | 44 | 62.1% | 30.5% | 0.409 | 34 |
| semgrep-rules (`b26496d`) | 42 | 28 | 60.0% | 17.1% | 0.267 | 17 |

**The ruleset comparison of §14 survives a held-out test**: 0.4.1 against semgrep-rules,
46 vs 13 discordant detections (p = 0.00002), 19 vs 5 on detection that also goes quiet after
the fix (p = 0.007), at equal precision, on either engine. Recall on unseen CVEs is 32%, not
the 38–42% of the development corpus. 0.4.1 has the highest held-out recall and F1; its
margin over Vygl Focus is three cases (p = 0.45).

**The precision audit did not transfer.** In-sample it raised precision from 65% to 74% and
F1 from 0.51 to 0.56 (credited detections 33 vs 8, p = 0.0001). On held-out CVEs the same
comparison is 62% vs 60% and 5 vs 2. Its supported benefit is volume on application code
(12,491 → 897 findings on 12 production codebases), not accuracy on CVEs. This is the third
instance of the pattern in §15.4: an in-sample difference that did not survive new data.

### 16.2 Correction to §14: the scorer under-counted TypeScript

The scorer gave a `.ts` target only the `typescript/` rule directory, while in production
JavaScript rules also run on TypeScript files and both rulesets keep most such rules under
`javascript/`. Corrected for every ruleset (rules commit `bd06d67`). Rescored, the §14 corpus
gives 123 detections for Vygl Sense (published 121) and 75 for semgrep-rules
(published 73). The §14 tables are not regenerated; the conclusion is unchanged.

### 16.3 The verifier, on held-out CVEs and with a second model

§12 and §15 found the verifier net-harmful to F1 on the development corpus with
glm-5.3-flash. On the 252 held-out CVEs, production policy:

| | no verifier | glm-5.3-flash | qwen3.8-27b |
|---|---|---|---|
| Vygl Sense | 75 TP / 50 FP, P 60.0%, F1 0.416 | 67 / 27, P 71.3%, F1 0.407 | 57 / 26, P 68.7%, F1 0.360 |
| Vygl Focus | 72 / 44, P 62.1%, F1 0.409 | 60 / 25, P 70.6%, F1 0.375 | 57 / 23, P 71.2%, F1 0.362 |
| semgrep-rules | 42 / 28, P 60.0%, F1 0.267 | 34 / 14, P 70.8%, F1 0.232 | 33 / 15, P 68.8%, F1 0.225 |

**§15's conclusion replicates on unseen data and with a different model**: precision up
about ten points, 8 to 18 real detections discarded, F1 no better. The verifier rejects
29% of the findings that sit on a known vulnerable line — the caller-context gap of §11.5.
The two models make the same keep-or-drop call on 80–85% of findings. Both required
thinking to be switched off to return any answer.

### 16.4 Production code

On a fresh snapshot of 12 production codebases (1.69 M lines): 12,491 findings for 0.4.1,
897 post-audit, 460 for semgrep-rules (security rules). Verifier-confirmed sites
(glm-5.3-flash): 83, 72 and 31. These are model verdicts without human adjudication, on the
projects the audit was tuned against at newer commits.

### 16.5 A third ruleset: GitLab SAST rules

GitLab's `sast-rules` (commit `83144bd`, 17 Nov 2026, 593 rules) on the same cases, scorer
and engine: **22** of the 252 held-out CVEs detected (credited 9), against 42 for
semgrep-rules and 72–75 for vygl-rules; on the development corpus 64 of 319, close to
semgrep-rules' 75. 21 of GitLab's 22 held-out detections are also made by vygl-rules, which
vendors 214 rules from that repository. Production: 453 findings on the 12 codebases
(semgrep-rules 460), of which glm-5.3-flash confirms 15 sites (semgrep-rules 31, vygl-rules
post-audit 72). With the verifier on, held-out detections fall from 22 to 18 (glm-5.3-flash)
and 16 (qwen3.8-27b). Details and caveats (CWE mapping, version dates) in
[`PRECISION-AUDIT.md`](PRECISION-AUDIT.md).

### 16.6 The stack: vygl-rules with Checkov

vygl-rules covers application code by design; infrastructure-as-code is left to Checkov, which
ships with it. §16.1–16.5 compare application rules only. At stack level, on the 40
hand-confirmed issues of the Aug 2026 corpus (in-sample), Vygl Focus + Checkov have a finding
at 35, Focus alone at 18, Checkov alone at 17, and Semgrep's full ruleset at 21. On the 12
production codebases the stack raises 897 + 471 = 1,368 findings against 460 + 860 = 1,320 for
semgrep-rules with its infrastructure, configuration and generic rules included.

### 16.7 Three verifier runs, and a second scorer correction (Dec 2026)

Run three times on the same findings, glm-5.3-flash changes its keep-or-drop decision on about
one finding in five (same decision in all runs on 73–86% of held-out findings). Every
comparison of §16.3–16.5 between rulesets holds in each run: with the verifier on, the vygl
editions keep 60–69 held-out detections against 31–34 for semgrep-rules and 17–18 for GitLab's
rules, and confirm 72–94 production sites against 31–36 and 14–17 (Sense ahead of Focus in two
runs, behind in one). Single-run differences of a
few cases between verified settings do not hold: Vygl Sense and Vygl Focus close the same
share of caught CVEs after the fix (71.9–81.8% against 72.5–76.5%), so the "best setting"
read from one run is withdrawn. Verifier results are now reported as three-run means and
ranges. qwen3.8-27b runs 2–3 are paused.

Two more models were run three times each on the same alerts (through OpenRouter, each
pinned to one deployment). Both are steadier than glm-5.3-flash (5.7% and 6.8% of held-out
findings change decision, against 19.4%); qwen4-35b-a3b is more lenient (it discards 22–26 of
211 held-out detections per run, glm-5.3-flash 27–39) and DeepSeek V4.1 Flash 1017 stricter
(48–52). Every between-ruleset comparison holds with every model in every run. How many
production sites a model confirms depends on the model: qwen4-35b-a3b about twice as many as
glm-5.3-flash, DeepSeek V4.1 Flash 1017 somewhat fewer. Over the nine runs Vygl Sense confirms
more production sites than Vygl Focus in seven, keeps more held-out detections in six (as many
in one) and closes a larger share after the fix in four. Details: "Two more verifier models,
three runs each".

A routing test written to stop the §16.2 defect from recurring found the scorer still
skipping rules filed outside their language's folder (C rules declaring C++, several
semgrep-rules folders). A parity gate that rescans every scored file the production way found
0–2 changed cases per ruleset and corpus. The scorer now routes by each rule's declared
languages (rules repository `04f4db9`); every CVE run is being rescored twice, and the
parity gate must pass for every ruleset before the corrected figures replace the current ones.
Details: [`PRECISION-AUDIT.md`](PRECISION-AUDIT.md), "Three runs of the verifier" and "A second
scorer correction".
