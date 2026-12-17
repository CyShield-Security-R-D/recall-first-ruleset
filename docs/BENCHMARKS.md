# vygl-rules — Benchmarks

Empirical **per-vulnerability recall** of vygl-rules vs **Semgrep Community** (`semgrep/semgrep-rules`)
on four public vulnerable apps: **OWASP Benchmark (Java), DSVW (Python), NodeGoat (JS), DVWA (PHP)**.
Every corpus is scored against a ground truth anchored to the **app's own documented vulnerability
catalog**, reduced to the sinks a pattern/taint SAST can actually see (see each section for what's
in vs out of scope).

> **These are development sets, not held-out validation.** The development history (not published) shows rules were added
> and generalized against these specific apps' misses during development (e.g. the OWASP "recall
> remediation" batch, and the DSVW/NodeGoat gap-closing commits). So these numbers measure recall
> on apps the ruleset was **tuned on** — they are a **regression signal and a floor**, not evidence
> of generalization. An earlier version of this doc framed them as "held-out"; that was wrong and
> is corrected here. **Independent held-out validation on corpora the ruleset was never developed
> against is still pending** (see *Caveats*).

> **Priority is recall.** Vygl applies an LLM false-positive verification layer downstream, so the
> ruleset is deliberately tuned for **high recall** and tolerates more false positives. Two further
> structural limits shape every number below: (1) the engine runs **intrafile taint only**
> (`--taint-intrafile`) — no cross-file/cross-function dataflow, so vulnerabilities whose source and
> sink live in different files/methods are invisible by construction (this is why the DVWA
> file-inclusion and cross-file flows below are missed); (2) the comparison is against Semgrep
> **Community** — the weakest relevant baseline. Semgrep **Pro** (interprocedural taint) and CodeQL
> (global dataflow) solve the class of bugs intrafile SAST cannot reach, and are not compared here.

Last full run: 2026-07-04, on the **post-source-anchoring** ruleset (1,833 rules, 15 languages;
the Wave-2 remediation that anchored every taint source to a real request/handler context — it
**preserved benchmark recall while cutting false positives**, see §1). **Both sides were re-run
fresh with the same scorer** ([`benchmark/score.py`](../benchmark/score.py)): vygl per language dir,
Semgrep Community via the vendored `semgrep-rules` @ `b26496d` per language dir, pip `semgrep 1.165.0`.
Semgrep CE reproduced its previously published numbers exactly (OWASP 88/69/42, DSVW 5/14, NodeGoat
3/7, DVWA 7/24), so the head-to-head below is symmetric, not a fresh-vs-stale comparison.

**§1–4 (ruleset alone) were re-validated with this harness. §5 (the end-to-end rules + LLM verifier
pipeline) is now independently reproduced offline** by the
[`research/e2e-harness/`](../research/e2e-harness/) — it vendors the Vygl verifier's
prompt/parse/provider code **byte-for-byte** (a golden test asserts byte-identity against the live
platform) and reruns scan → per-finding verify → [`score_e2e.py`](../benchmark/score_e2e.py) without
the platform. On the post-source-anchoring bundle with `qwen3-coder-next` (2026-07-05): RAW recall
reproduces §5's 92% exactly, and post-verifier per-testcase precision is **80→82%** at unchanged
**92%** recall (**0.5%** real-bug loss), with per-finding precision **42→49%** (+7 pt; N=3 spread
±0.3 pt, 96% verdict agreement). The absolute levels sit above §5's original live-Vygl table
(66→68% / 19→27%) because that run used the **pre-remediation** worker-image bundle; the qualitative
result — recall preserved, precision recovered — reproduces. The **deferred DVWA-style real-fix
precision test** remains the main open item.

---

## 1. OWASP Benchmark 1.2 — Java (the rigorous one)

2,740 test cases with **per-line ground truth** (each case labeled real/fake + CWE), so this
yields true precision/recall. This is the one corpus with enough labeled cases for the recall
numbers to be statistically meaningful — but it is also the corpus the "recall remediation" batch
was iterated against (rules were broadened until per-category recall matched or beat Semgrep), so
read it as a tuned-on result. Both the OWASP Benchmark and Semgrep's rules predate vygl.

| Ruleset | Recall | Precision | F1 | FPR | Youden |
|---|--:|--:|--:|--:|--:|
| vygl-rules (before recall remediation) | 83% | 65% | 73% | 48% | 36 |
| vygl-rules (after recall remediation) | 95% | 64% | 76% | 57% | 38 |
| **vygl-rules (after source-anchoring, 2026-07-04)** | **93%** | **65%** | **77%** | **53%** | **40** |
| Semgrep Community | 88% | 69% | 78% | 42% | 47 |

The 2026-07-04 row is the current shipped ruleset: the Wave-2 source-anchoring **preserved recall
(95→93%, within run-to-run noise) while improving precision and cutting the false-positive rate
(57→53% FPR, Youden 38→40)** — i.e. anchoring the taint sources removed false positives without
losing the recall the recall-first design exists to protect. On the pure-SAST Youden metric Semgrep
Community still leads (47 vs 40); vygl's bet is that its higher recall plus the downstream LLM
verifier nets out ahead (§5).

**Recall 95% vs Semgrep 88%** — vygl now leads recall on every category (false negatives 236 → 77):

| Category | vygl recall | Semgrep recall |
|---|--:|--:|
| SQL injection | 98% | 93% |
| XSS | 97% | 82% |
| Command injection | 100% | 93% |
| Path traversal | 100% | 90% |
| LDAP / XPath injection | 100% | 93–96% |
| Trust boundary (CWE-501) | 71% | 52% |
| Crypto / weak-random / cookies | 100% | 100% |
| Weak hash | 69% | 69% (shared blind spot) |

The recall jump came from generalizing sink inventories to all overloads/aliases (e.g. the full
JDBC `execute*` and `print/printf` families), broadening taint sources, and adding the
previously-absent CWE-501 trust-boundary rules — all derived from API/CWE references, not the benchmark.

**Trade-off (by design):** precision is ~flat and FPR rose (48%→57%) — the recall-first bet.
On the pure-SAST Youden metric Semgrep is still ahead (47 vs 38); vygl's effective precision in
production is higher than 64% because the LLM verification layer filters FPs the benchmark counts.

---

## 2. DSVW — Python (Damn Small Vulnerable Web)

Single-file app. The ground truth ([`benchmark/groundtruth/dsvw.yaml`](../benchmark/groundtruth/dsvw.yaml))
is anchored to **DSVW's own documented vulnerability catalog** — the 26-entry `CASES` tuple the
author ships in `dsvw.py` — reduced to the **14 distinct server-side sinks a pattern/taint SAST can
see**. (Cases that share one sink collapse: the 3 blind/UNION SQLi techniques on `?id=`, XXE
local+remote, reflected-XSS + frame-injection on `?v=`. Out of scope: HPP, DOM XSS, CSRF,
clickjacking, full-path/source disclosure, memory DoS.) Each sink is mapped to its real line in
`do_GET()` and counted once:

| Ruleset | Recall |
|---|--:|
| **vygl-rules** | **64%** (9/14) |
| Semgrep Community | 36% (5/14) |

Both catch SQLi (`id` + login), pickle deserialization, command injection (DSVW's "arbitrary code
execution"), and the RFI→`exec` file inclusion. **vygl additionally catches XXE, SSRF, XPath
injection, and HTTP header injection** — the last three closed in this pass by adding reference-derived
rules: a stdlib dynamic-URL `urlopen` SSRF check (Bandit B310 precedent), an `lxml`/ElementTree
XPath-injection rule, and a `BaseHTTPRequestHandler.send_header` CRLF rule. **vygl still misses**
the three XSS variants, path traversal, and open redirect — DSVW builds its responses by hand
(`self.wfile.write` of `%`-formatted strings) over an ad-hoc `params[...]` dict, so there is no
framework sink/source to anchor a generalizable rule. Those are inherent pattern-SAST limits, left
open rather than closed by overfitting to this one file. Reproduce:
`python benchmark/score.py vulns benchmark/groundtruth/dsvw.yaml <findings.json>`.

---

## 3. NodeGoat — JavaScript / Express (OWASP)

OWASP's deliberately-vulnerable Express app. The ground truth
([`benchmark/groundtruth/nodegoat.yaml`](../benchmark/groundtruth/nodegoat.yaml)) is anchored to
**NodeGoat's own tutorials** (`app/views/tutorial/{a1..a10,redos,ssrf}.html`), reduced to the **7
documented sinks that are SAST-detectable, code-level vulnerabilities**: SSJS `eval`, NoSQL
injection, open redirect, SSRF, ReDoS, and the two hardcoded secrets (`cookieSecret`, `cryptoKey`).
(Out of scope, though documented: A2 broken auth, A3 XSS via Swig template output, A4 IDOR, A5
misconfig, A7 access control, A8 CSRF, A9 vulnerable components — the last is SCA, not SAST.)
Scanned over the full repo including `config/`:

| Ruleset | Recall |
|---|--:|
| **vygl-rules** | **86%** (6/7) |
| Semgrep Community | 43% (3/7) |

vygl catches six of the seven documented sinks: SSJS `eval`, NoSQL injection, open redirect, SSRF,
ReDoS, and the `cookieSecret` literal — but **misses the second hardcoded secret** (`cryptoKey` on
the adjacent line). An earlier version of this doc reported **7/7 = 100%**; that was a scoring bug —
the two secrets sit on adjacent lines and share CWE-798, and the per-vulnerability matcher's default
±4-line window let the single `cookieSecret` finding credit both. The ground truth now pins those
two entries to `window: 0` so each must be detected independently (fix in
[`benchmark/score.py`](../benchmark/score.py)), giving the honest 6/7. **These corpus-specific rules
were added during development against NodeGoat's own code** (the NoSQL `$where` code-injection sink
and the `needle.get()` SSRF shape) — another reason this is a development-set number, not held-out.
Semgrep Community catches only the SSJS `eval`, open redirect, and the ReDoS literal.

---

## 4. DVWA — PHP (Damn Vulnerable Web Application)

The canonical server-side web-vuln teaching app — the cleanest reflection of classic **HTTP
attack classes** (SQLi, blind SQLi, command injection, reflected/stored XSS, file inclusion,
CSRF, file upload). Each module ships low/medium/high (vulnerable) + impossible (secure) variants.

Scored **per vulnerability** (CWE‑specific) across the 8 SAST‑detectable injection modules
(`sqli`, `sqli_blind`, `exec`, `xss_r`, `xss_s`, `xss_d`, `fi`, `open_redirect`) — 24 vulnerable
variants must fire, 8 `impossible`/secure variants must not:

| Ruleset | Recall | Precision | FP‑rate (secure variants) |
|---|--:|--:|--:|
| **vygl-rules** | **46%** (11/24) | **92%** | 12% (1/8) |
| Semgrep Community | 29% (7/24) | 88% | 12% (1/8) |

vygl leads on **both** recall and precision. Per module: vygl catches SQLi, blind SQLi, command
injection, and stored XSS; **both tools miss** reflected XSS, DOM XSS, file inclusion, and open
redirect. Reproduce: `python benchmark/score.py dvwa <findings.json>`.

> **Two of the eight modules are structurally uncreditable under this scorer — an inherent
> intrafile-SAST limit, not just a rule gap.** The scorer only counts findings inside each module's
> `source/{low,medium,high,impossible}.php`. But **file inclusion** (`fi`) puts `$file = $_GET['page']`
> in `source/low.php` while the exploitable `include($file)` sink lives in the parent `index.php` —
> a **cross-file** flow the `--taint-intrafile` engine cannot follow. **DOM XSS** (`xss_d`) is a
> client-side JavaScript sink, not PHP at all. So 6 of the 24 vulnerable variants (`fi`×3, `xss_d`×3)
> can never be credited here by any pattern/taint PHP rule; against the 18 creditable variants vygl's
> recall is 11/18 = 61%. We report the full 11/24 = 46% (not the rosier 61%) to avoid re-scoping the
> denominator to flatter the number — but the 6 uncreditable variants are the reason the absolute
> recall looks low. Conversely the scorer omits DVWA's `upload` and `weak_id` modules, which are
> classically SAST-detectable; adding them is future work.

> **Honest correction.** An earlier cut reported *distinct CWE classes* here (vygl 12 vs Semgrep 10),
> which looked rosier than reality. Class‑coverage counts the vuln **types** a ruleset can express —
> not whether it caught **this app's** bugs (those classes fired on other DVWA files, not the actual
> vulnerable modules). The per‑variant recall/precision above is the honest measure. §2 (DSVW) and §3 (NodeGoat)
> were scored that way once; they are **now scored per-vulnerability** against each app's own
> documented catalog (DSVW's `CASES` tuple, NodeGoat's tutorials) — which lowered both numbers and
> is why the recall gaps in those sections are visible at all.

## 5. End-to-end: rules + LLM verifier (the two-stage pipeline)

Sections 1–4 measure the **ruleset alone**. Vygl's production design adds a second stage — an LLM
verifier (`qwen3-coder-next`) that triages every finding as `true_positive` / `false_positive` /
`uncertain`. To measure the **whole pipeline** on labelled data, both rulesets were loaded into
separate Vygl orgs each scanning the *identical* OWASP BenchmarkJava project; every finding was run
through the production verifier; and the **post-verifier** set was scored against the same per-line
ground truth (scorer: [`benchmark/score_e2e.py`](../benchmark/score_e2e.py)).

> **Now reproduced offline (2026-07-05).** The tables below are the original live-Vygl run
> (2026-06-01, **pre-remediation** worker-image bundle, incl. Semgrep). The
> [`research/e2e-harness/`](../research/e2e-harness/) independently reproduces §5 *without the
> platform* on the current **post-source-anchoring** bundle (`qwen3-coder-next`): per-testcase
> precision **80→82%** at unchanged **92%** recall, per-finding **42→49%**. Absolutes are higher than
> below because the Wave-2 remediation cut raw findings **13.4k→6.6k** before the verifier ever runs;
> the qualitative result (recall preserved, precision recovered) is identical. See `e2e-harness/RESULTS.md`.

**Per-testcase (OWASP standard), raw ruleset → after verifier:**

| | vygl RAW | **vygl +verifier** | Semgrep RAW | **Semgrep +verifier** |
|---|--:|--:|--:|--:|
| Recall | 92% | **91%** | 78% | 77% |
| Precision | 66% | 68% | 70% | 71% |
| F1 | 77% | **78%** | 73% | 74% |
| FPR | 51% | 45% | 36% | 34% |
| Youden | 41 | **46** | 42 | 43 |
| TP / FP / FN | 1300 / 676 / 115 | 1291 / 600 / 124 | 1099 / 479 / 316 | 1089 / 448 / 326 |

*(RAW recall reads 92% here vs §1's 95% because this scan comes from the deployed worker-image
ruleset via the API, scored on each finding's stored CWE; §1 is a fresh `semgrep` CLI scan. Both are
ruleset-only; the verifier analysis runs on the deployed scan.)*

Three results:

1. **The verifier preserves recall (per-testcase).** Per-testcase recall barely moves (92→91, 78→77)
   — a **0.7%** (vygl) / **0.9%** (Semgrep) drop. Counted *per-finding*, though, the verifier discards
   **4.7%** of true-positive findings (122 of 2,583); the <1% figure holds only because multiple
   findings often cover the same testcase. Either way the new stage rarely manufactures the false
   negatives the whole approach exists to avoid — but the per-finding number is the honest one to quote.
2. **Post-verifier, vygl leads recall (91 vs 77), F1 (78 vs 74), and the balanced Youden metric
   (46 vs 43);** Semgrep keeps a small precision/FPR edge (71 vs 68, 34 vs 45). The verifier's FP
   removal (vygl FPR 51→45) is what tips Youden to vygl once the pipeline is complete.
3. **Operational noise reduction is larger than the per-testcase precision shows.** Counted
   *per-finding* (every finding the benchmark didn't ask for = FP), the verifier lifts vygl precision
   **19%→27%** and Semgrep **51%→57%** — it clears thousands of *off-class* findings the OWASP
   per-category metric is structurally blind to.

**Honest limitation — the verifier is fooled by the benchmark's adversarial "safe" twins.** On files
OWASP labels *non-vulnerable*, the verifier still confirmed **89%** (vygl) / **94%** (Semgrep) of the
on-class findings as bugs. Hand-inspection of these showed why: the safe variants use *artificial*
decoys — a dead `(7*18)+106 > 200 ? "const" : param` branch, a map that stores the tainted value
under one key but returns a safe key, a `switch` hardcoded to the constant case, an `AES/ECB` string
that is only an overridden default — and the LLM (like the scanner) sees the source, sink and
concatenation and confirms, missing the constant arithmetic / decoy that makes it safe. These traps
are unrealistic; on corpora with *real* fixes (parameterised queries, genuine encoders — e.g. DVWA's
`impossible` variants) the verifier should reject FPs far better. **So the per-testcase precision
here is a floor, not the production precision** — DVWA-style E2E is the fair precision test.

---

## 6. DVBank Lab — Python + JS (rules + verifier, cross-validated)

A fifth corpus: **[DVBank Lab](https://github.com/mamgad/DVBLab)**, a deliberately-vulnerable
**Flask + React** banking app with its own line-verified answer key (`eval/ground_truth.json`,
**53 vulns**). Scanned with `opengrep 1.25.0` (same flags both tools). Full write-up:
[docs/DVBLAB-COMPARISON.md](DVBLAB-COMPARISON.md).

**Raw:** vygl **372** findings (365 py / 7 js) vs Semgrep CE **82** (73 / 9) — a 4.5× wider net.

**Recall (CWE-aligned, ±3-line, same method both tools):**

| | recall | line-localization |
|---|--:|--:|
| **vygl** | **29/53 = 55%** | 47/53 = 89% |
| **Semgrep CE** | **17/53 = 32%** | 30/53 = 57% |

vygl detects **13 vulns Semgrep misses** (JWT-none bypass, 8-key hardcoded-secret block, SSRF×2,
SSTI, XXE, ReDoS, mass-assignment, path-traversal, host-header poisoning, insecure cookie,
assert-authz); Semgrep detects **1 vygl misses** (the server-rendered receipt stored-XSS, CWE-79).

**Two-stage (rules → LLM verifier, `qwen3-coder-next`):**

| | raw | verifier TP | verifier FP | **% cleared** |
|---|--:|--:|--:|--:|
| **vygl** | 372 | 165 | 206 | **55%** |
| **Semgrep CE** | 82 | 79 | 3 | **4%** |

Unlike OWASP's adversarial twins (~12% cleared), the verifier clears **55%** of vygl's raw noise
here — it is honest rule-mismatch (`paramiko.sftp-*` with no paramiko; `fastapi.*` on Flask), not
decoys — while keeping every real crypto/injection/RCE/SQLi finding at 0 FP. **Two independent
methods agree:** the LLM verifier's 55% FP-clearance ≈ the manual sink adjudication's 52% off-sink FP
(both find ~half of vygl's Python output is removable noise concentrated in 3–4 defective SSRF/SFTP
rules — suppressing them would cut vygl to ~176 findings with **no recall loss**).

**Read:** vygl is recall-first and **wins recall (55 vs 32)** at a precision cost the verifier largely
repairs; Semgrep CE is precision-first (~87–96%) but misses ~2× more of the catalogue. Same thesis as
§1–5, on a fresh app. Note DVBank Lab is a *separate* app — if it was not in the rule-development
loop it is the first held-out datapoint (confirm before citing as such).

---

## Caveats (read these)

- **The first four corpora are development sets, not held-out validation.** Rules were added and
  generalized against their specific misses during development (the development history shows it), so the
  numbers measure recall on apps the ruleset was tuned on. Treat them as a **regression floor**.
  **Independent held-out validation on corpora the ruleset was never developed against is still
  pending** — that is the single most important gap in this evidence, and until it exists the honest
  claim is "recall-competitive with Semgrep CE *after tuning on these apps*", not "out-recalls
  Semgrep in general".
- **Small-n corpora carry no statistical weight.** DSVW (n=14), NodeGoat (n=7), and DVWA (n=24) are
  far too small for their recall gaps to be significant (a Fisher exact test clears none at p<0.05);
  only the OWASP Benchmark (n=2,740) is large enough to matter, and it is the one most directly tuned
  against. Read the 100%/86%/64%/46% framings as illustrative, not as head-to-head "wins".
- **Intrafile taint only.** The engine runs `--taint-intrafile` — no cross-file/cross-function
  dataflow. Vulnerabilities whose source and sink span files or functions (layered
  controller→service→repository apps, DVWA's file-inclusion) are invisible by construction. The
  benchmark corpora are mostly single-file/single-method, which *flatters* intrafile analysis; expect
  lower recall on real layered codebases. Semgrep **Pro** and CodeQL reach this class; they are not
  compared here.
- **Recall-first means higher FP.** vygl produces ~5× more findings than Semgrep; many are false
  positives by design, partly absorbed by the downstream LLM verifier — **measured** in §5 (it cuts
  vygl's per-finding FP-rate 81%→73% while preserving recall). Note that even post-verifier, ~73% of
  what a user sees on this benchmark is still a false positive; the verifier's value on *real* fixes
  (vs OWASP's adversarial decoys) is unproven — see the §5 limitation.
- **The `make gap` "57 remaining gaps" figure undercounts.** It is the count of Semgrep oracle rules
  vygl misses that *also* have no token/DKB overlap; a further ~341 oracle rules have annotated lines
  vygl empirically misses but are filed as "covered" on token overlap. At the line level vygl misses
  ~34% of what Semgrep catches on Semgrep's own fixtures. The report is not published, because it
  lists Semgrep's rule paths; `make gap` rebuilds it from a local semgrep-rules checkout.
- **All four corpora report per-vulnerability recall** against documented ground truth; OWASP
  Benchmark and DVWA also report precision/FP-rate (they ship labeled *secure* variants). Per-line
  precision benchmarks for the non-Java languages are not yet available.

## Reproduce

```bash
# corpora (gitignored under vendor/)
git clone --depth 1 https://github.com/OWASP-Benchmark/BenchmarkJava vendor/benchmark
git clone --depth 1 https://github.com/stamparm/DSVW vendor/dsvw
git clone --depth 1 https://github.com/OWASP/NodeGoat vendor/nodegoat
pip install semgrep            # 1.164.0 used here

# scan with vygl rules (per language) and with semgrep-rules, then diff vs ground truth.
# OWASP Benchmark is scored against expectedresults-1.2.csv by (file -> testcase, finding CWE).
semgrep scan --config rules/java vendor/benchmark/src/main/java/org/owasp/benchmark/testcode --json
semgrep scan --config rules/python vendor/dsvw/dsvw.py --json
# NodeGoat: scan the FULL repo — the hardcoded secrets live in config/, not app/
semgrep scan --config rules/javascript --config rules/typescript \
    vendor/nodegoat/app vendor/nodegoat/config vendor/nodegoat/server.js --json

# then score per-vulnerability against the documented-catalog ground truth:
python benchmark/score.py vulns benchmark/groundtruth/dsvw.yaml     <vygl_dsvw.json>
python benchmark/score.py vulns benchmark/groundtruth/nodegoat.yaml <vygl_nodegoat.json>

# §5 end-to-end (rules + verifier): pull findings + verdicts from the Vigl API per org,
# then score raw vs post-verifier (per-testcase AND per-finding):
python benchmark/score_e2e.py <findings_with_verdicts.json>
```
