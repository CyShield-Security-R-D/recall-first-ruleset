# End-to-end pipeline evaluation — paper-ready results

Drop-in results + prose for the manuscript. Addresses the reviewer's Experiment 1 (end-to-end on
labelled data), Experiment 2 (verifier false-negative rate), reporting fix #6 (four-state verdict
accounting), and reframing #7 (own the precision deficit). Numbers are final (verification 100%
complete; run 2026-06-01).

> **Now reproducible offline (2026-07-05).** This run used the live Vygl platform on the
> **pre-remediation** worker-image bundle. The
> [`research/e2e-harness/`](../research/e2e-harness/) reruns the same pipeline (verifier
> prompt/parse vendored byte-for-byte) *without* the platform on the current **post-source-anchoring**
> bundle with `qwen3-coder-next`: RAW findings **13.4k→6.6k** (remediation cut the noise),
> per-testcase precision **80→82%** at **92%** recall (0.5% real-bug loss), per-finding **42→49%**
> (N=3 spread ±0.3 pt). Same qualitative result, higher absolutes on the cleaner bundle. Full record:
> `e2e-harness/RESULTS.md`.

## Setup

Two isolated Vygl organizations each scan the **identical** OWASP Benchmark 1.2 Java project
(2,740 test cases, 1,415 real). One org runs the **vygl** ruleset, the other **Semgrep Community**.
Every finding is then triaged by the production LLM verifier (`qwen3-coder-next`) into
`true_positive` / `false_positive` / `uncertain`. The *post-verifier* finding set (only
`true_positive` reaches the developer) is scored against the benchmark's per-line ground truth,
using the same category→CWE map for both tools. Scorer: `benchmark/score_e2e.py`.

## Table 1 — Per-test-case (the standard OWASP metric)

| Metric | vygl (rules only) | **vygl + verifier** | Semgrep (rules only) | **Semgrep + verifier** |
|---|--:|--:|--:|--:|
| TP | 1300 | 1291 | 1099 | 1089 |
| FP | 676 | 600 | 479 | 448 |
| FN | 115 | 124 | 316 | 326 |
| TN | 649 | 725 | 846 | 877 |
| **Recall** | 92% | **91%** | 78% | 77% |
| **Precision** | 66% | 68% | 70% | 71% |
| **F1** | 77% | **78%** | 73% | 74% |
| FPR | 51% | 45% | 36% | 34% |
| Youden (J) | 41 | **46** | 42 | 43 |

## Table 2 — Per-finding (operational noise; every finding the benchmark did not request = FP)

| | vygl rules | **vygl + verifier** | Semgrep rules | **Semgrep + verifier** |
|---|--:|--:|--:|--:|
| Findings | 13,438 | 9,161 | 2,721 | 2,417 |
| True positives | 2,583 | 2,461 | 1,400 | 1,388 |
| False positives | 10,855 | 6,700 | 1,321 | 1,029 |
| **Precision** | 19% | **27%** | 51% | **57%** |
| FP-rate | 81% | 73% | 49% | 43% |

## Table 3 — Verifier verdict distribution (reviewer fix #6: account for all four states)

| Verdict | vygl | Semgrep |
|---|--:|--:|
| `true_positive` | 9,161 | 2,417 |
| `false_positive` (cleared) | 4,247 | 304 |
| `uncertain` (surfaced, flagged low-confidence) | 29 | 0 |
| `unanalysed` (pending) | 1 | 0 |
| **Total** | 13,438 | 2,721 |

## Key findings

**1. The verifier preserves recall (Experiment 2 — the central risk).** Of the real vulnerabilities
the ruleset correctly detected, the verifier *genuinely* rejected only **0.7%** for vygl (9 of
1,300) and **0.9%** for Semgrep (10 of 1,099). Per-test-case recall is essentially unchanged across
the second stage (92→91, 78→77). The thesis depends on false negatives being unrecoverable and the
new LLM stage being a place they could be manufactured; we measure that it almost never does.

**2. End-to-end, the recall-first ruleset wins the aggregate metrics.** After verification, vygl
leads on recall (91 vs 77), F1 (78 vs 74), and the balanced Youden index (46 vs 43). Semgrep retains
a modest precision/FPR edge (71 vs 68; FPR 34 vs 45). The verifier's false-positive removal
(vygl FPR 51→45) is what carries Youden in vygl's favour once the full pipeline is applied.

**3. The verifier's value is larger operationally than the per-category metric shows.** Counted
per-finding (Table 2), the verifier raises vygl precision 19%→27% and Semgrep 51%→57% — it clears
thousands of *off-class* findings (e.g. a CWE-89 alert on a hashing file) that the per-category
metric cannot see, because OWASP grades each file only under its single designated category.

## The precision deficit, owned (reviewer reframing #7)

Per-category precision recovery on this benchmark is small (vygl 66→68, Semgrep 70→71). The cause is
not verifier laziness but the benchmark's construction: its *non-vulnerable* test cases are
adversarial twins of the vulnerable ones. On files labelled safe, the verifier still confirmed
**89%** (vygl) / **94%** (Semgrep) of on-class findings as bugs. Manual inspection of a category
spread showed the safe variants defeat the LLM with *artificial* control-flow decoys — a dead
`(7*18)+106 > 200 ? "const" : param` ternary, a map that stores the tainted value under one key and
returns a safe key, a `switch` hardcoded to a constant case, an `AES/ECB` string that is only an
overridden default. The LLM, like the scanner, reads the untrusted source, the dangerous sink and
the concatenation and confirms — missing the constant arithmetic that makes the path unreachable.
These decoys do not occur in real code, so **the per-category precision here is a floor, not the
production precision.** The fair precision test uses corpora whose secure variants apply *real*
fixes (parameterised queries, genuine output encoders), e.g. DVWA's `impossible` variants; that
evaluation is the appropriate next experiment and is noted as future work.

## Second corpus — DVBank Lab (2026-07-05, cross-validated)

A second labelled two-stage run on **[DVBank Lab](https://github.com/mamgad/DVBLab)** (Flask + React,
53-vuln answer key), same verifier (`qwen3-coder-next`), `opengrep 1.25.0`. Full write-up:
[DVBLAB-COMPARISON.md](DVBLAB-COMPARISON.md).

| tool | raw | verifier TP | verifier FP | **% cleared** | recall (CWE-aligned) |
|---|--:|--:|--:|--:|--:|
| **vygl** | 372 | 165 | 206 | **55%** | **29/53 = 55%** |
| **Semgrep CE** | 82 | 79 | 3 | **4%** | 17/53 = 32% |

Two takeaways that complement the OWASP run above: (1) **verifier clearance scales with raw noise** —
55% here vs ~31.6% on OWASP, because DVBLab's FPs are honest rule-mismatch (`paramiko.sftp-*` with no
paramiko, `fastapi.*` on Flask), not adversarial decoys; (2) an **independent manual adjudication**
against the answer key found 52% of vygl's Python findings are off-sink FP — corroborating the
verifier's 55% clearance from a different method. vygl wins recall 55 vs 32; Semgrep's one unique
catch is the server-rendered receipt XSS (CWE-79).

## Reporting notes for the manuscript

- Report per-corpus numbers as primary; do **not** average recall across corpora of unequal size
  (reviewer fix #4). The OWASP Benchmark (2,740 cases) is the rigorous point.
- Report recall over both the SAST-observable subset **and** the full documented catalogue where
  applicable (reviewer fix #5); the gap quantifies what pattern/taint SAST structurally cannot reach.
- State the precision deficit explicitly in the abstract (e.g. "rule-only precision is lower by
  design; the verifier preserves recall at <1% added FN while recovering operational precision; per-
  category precision recovery is bounded by the benchmark's adversarial safe variants").
- Single baseline (Semgrep CE) is intentional: it isolates the *ruleset* variable on a shared engine;
  cross-engine comparison (CodeQL, Snyk) is a separate study.
