# DVBank Lab — vygl-rules vs Semgrep Community (rules-only + LLM verifier)

A head-to-head SAST comparison on **[DVBank Lab](https://github.com/mamgad/DVBLab)** (a deliberately
vulnerable **Flask/Python + React/JS** banking app), scored against the app's own line-verified
answer key (`eval/ground_truth.json`, **53 documented vulnerabilities** with file/line/CWE). It adds
a fifth corpus to [BENCHMARKS.md](BENCHMARKS.md) and a second labelled corpus for the two-stage
pipeline of [e2e-pipeline-results.md](e2e-pipeline-results.md).

**Cross-validated:** two independent analyses were run and **agree** — (A) `opengrep` scan +
per-finding **LLM verifier** (`qwen3-coder-next`), and (B) `opengrep` scan + **manual sink
adjudication** against the answer key. Raw totals identical; vygl FP share **55% (verifier)** ≈
**52% (manual)**.

| Provenance | Value |
|---|---|
| App | `mamgad/DVBLab` (Flask backend + React frontend) |
| Engine | `opengrep 1.25.0`, `--taint-intrafile --no-strict --no-git-ignore`, same flags both tools |
| Rulesets | vygl `rules/{python,javascript}` vs vendored Semgrep Community `semgrep-rules/{python,javascript}` |
| Scope | `backend/` (Python) + `frontend/src/` (JS); `node_modules`/`course`/`docs` excluded |
| Ground truth | `eval/ground_truth.json` — 53 vulns, primary CWE + line_range |
| Verifier | OpenRouter `qwen3-coder-next`, Vigil prompt/parse vendored verbatim (e2e-harness) |
| Date | 2026-07-05 |

## 1. Raw scan (rules only, symmetric)

| | total | Python | JS | rule parse errors |
|---|--:|--:|--:|--|
| **vygl** | **372** | 365 | 7 | 1 (js `xss.script-tag-string-concat`) |
| **Semgrep CE** | **82** | 73 | 9 | 0 |

vygl casts a **4.5× wider net** — the recall-first design. Volume is inflated by duplication (many
rules per sink) and two wrong-context rule families that misfire on this app: `paramiko.sftp-*`
(58 findings; the app has **no** paramiko/SFTP) and `fastapi.*` (the app is **Flask**).

## 2. Recall vs the 53-vuln answer key (CWE-aligned, ±3-line window — same method both tools)

| | CWE-aligned recall | line-localization (generous) |
|---|--:|--:|
| **vygl** | **29/53 = 55%** | 47/53 = 89% |
| **Semgrep CE** | **17/53 = 32%** | 30/53 = 57% |

vygl wins recall decisively. **vygl detects 13 vulns Semgrep misses** — `jwt-none-alg-bypass`,
`hardcoded-secrets-block` (8 live keys), `hardcoded-flask-secret`, `ssrf-webhook-test`,
`ssrf-fetch-avatar`, `ssti-preview-email`, `xxe-import-data`, `redos-search-users`,
`mass-assignment-update-user`, `path-traversal-download`, `host-header-reset-poisoning`,
`insecure-session-cookie`, `assert-authorization`. **Semgrep detects exactly 1 vuln vygl misses:**
`stored-xss-receipt` (server-rendered f-string HTML at `transaction_routes.py:172`, CWE-79 — vygl
has no server-side-HTML XSS Python rule).

Design/logic vulns (IDOR/BOLA, missing rate-limit/headers/clickjacking, race condition, session
invalidation, business logic) are out of reach for pattern/taint SAST; neither tool detects them
(consistent with the intrafile-taint-only limitation).

## 3. Two-stage pipeline (rules → LLM verifier)

| | raw | verifier → TP (kept) | verifier → FP (suppressed) | **% cleared** |
|---|--:|--:|--:|--:|
| **vygl** | 372 | 165 | 206 | **55%** |
| **Semgrep CE** | 82 | 79 | 3 | **4%** |

The verifier cuts vygl's noisy net by **55%** while Semgrep (already precise) is barely touched.
It cleared the *right* things and kept the *right* things (per-rule verdicts): `paramiko.sftp-*`
2 TP / 56 FP, `fastapi.*` and off-sink SSRF mostly cleared, while **every** real
`md5`/`hardcoded-secret`/`command-injection`/`eval-exec`/`sqli` finding was kept at **0 FP**.
This is a far better verifier showcase than OWASP's adversarial twins (~12% cleared) because
DVBLab's noise is honest rule-mismatch, not decoys.

**Verifier soundness** (reasoning read directly): at `admin_routes.py:40` it cleared the mislabeled
`paramiko-SFTP`/`SSRF` claims *while noting the line has a real command-injection* (kept by the
correct rule) — per-claim adjudication, not rubber-stamping.

Distinct confirmed sink locations (dedup the multi-rule inflation): **vygl 74, Semgrep 53** (36
shared, 38 vygl-only, 17 Semgrep-only).

## 4. Precision

Two independent reads agree that **~half of vygl's raw Python output is removable noise**,
concentrated in 3–4 defective SSRF/SFTP taint rules:
- **LLM verifier:** cleared **206/372 = 55%** as FP.
- **Manual adjudication:** **189/365 Python findings = 52%** off-sink FP (e.g. `ssrf-user-url`
  flags `username = data.get('username')` as CWE-918; `sftp-path-traversal` fires 58× with no
  paramiko import). Suppressing ~4 bad rules would cut vygl to ~176 findings with **no recall loss**.
- **Semgrep CE precision ~87–96%** (manual ~87% — its noise is best-practice nits like
  `use-timeout`, `unspecified-open-encoding`; verifier 96%, keeping a few nits a human calls FP).
- **JavaScript: tie, both ~100% TP** (both flag the same `eval`, `innerHTML`/template-literal XSS,
  `postMessage`-no-origin bugs in `AdminPanel.js`).

## 5. Six concrete findings

1. **TP both** — `auth_routes.py:36` `SELECT ... '{username}'`: vygl `sql-injection` + Semgrep `tainted-sql-string` (CWE-89).
2. **TP vygl-only** — `admin_routes.py:18-25` 8 hardcoded live credentials (AWS/Stripe/SendGrid/GitHub/DB); vygl `hardcoded-secret` ×8, Semgrep CE 0.
3. **TP vygl-only** — `admin_routes.py:319` `re.match(user_pattern)` ReDoS (CWE-1333); Semgrep miss.
4. **Semgrep better** — `transaction_routes.py:172` unescaped `{transaction.description}` in HTML f-string; Semgrep `raw-html-format` (CWE-79), vygl never labels it XSS.
5. **FP vygl** — `auth_routes.py:15` `username = data.get('username')` flagged CWE-918 SSRF (no HTTP client) — the dominant mis-fire pattern (cleared by the verifier).
6. **FP/nit Semgrep** — `admin_routes.py:106/121/145` `use-raise-for-status` / `use-timeout` / `unspecified-open-encoding` — code quality, not security.

## 6. Bottom line

vygl is **recall-first and wins recall decisively (55% vs 32% CWE-aligned)** — surfacing secret
sprawl, JWT bypass, SSTI, XXE, ReDoS, mass-assignment and broken-access classes Semgrep CE can't
express — **at a real precision cost concentrated in 3–4 defective SSRF/SFTP taint rules**, ~55% of
which the LLM verifier removes while preserving every real bug. Semgrep CE is precision-first
(~87–96%), misses ~2× more of the catalogue, and its one clear win is the server-side XSS vygl
lacks. This reproduces the paper's thesis on a fresh app: the ruleset guarantees the bug is *in* the
raw set (RQ1), the verifier keeps it from being *buried* (RQ2).

## 7. Honest limitations

- **Single small app** (53 vulns, one language pair); not statistically powered.
- **Tuning status:** DVBank Lab is a separate teaching app; if it was **not** in the vygl rule
  development loop it is an independent (held-out) datapoint — confirm before citing it as such.
- vygl is a self-developed ruleset vs an **untuned** Semgrep CE baseline (not like-for-like).
- **Ground truth is single-primary-CWE**, so synonym labels can under-credit either tool.
- **Intrafile-taint only** — cross-file/logic/config vulns invisible to both by construction.
- Precision is measured on **deliberately-vulnerable** code, not a benign/real-fix corpus.
- **LLM non-determinism** (`temperature=0.1`): per-finding verdicts wobble ~±1 run-to-run.
- Dependency CVEs (doc §10) are **SCA**, out of SAST scope; excluded.

## Reproduce

```bash
git clone https://github.com/mamgad/DVBLab /tmp/dvblab
# vygl side
opengrep scan --json --taint-intrafile --no-strict --no-git-ignore \
  -f ~/vygl-rules/rules/python /tmp/dvblab/backend > vygl_py.json
opengrep scan --json --taint-intrafile --no-strict --no-git-ignore \
  -f ~/vygl-rules/rules/javascript /tmp/dvblab/frontend/src > vygl_js.json
# Semgrep Community side: same, with -f ~/vygl-rules/vendor/semgrep-rules/{python,javascript}
# verifier (two-stage): vygl-research/e2e-harness scripts/verify_ckpt.py over the finding-dicts
```
