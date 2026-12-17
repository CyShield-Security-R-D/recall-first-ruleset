# vygl-rules — Noise benchmark

The recall benchmarks ([`BENCHMARKS.md`](BENCHMARKS.md)) scan *deliberately-vulnerable* corpora to
prove the ruleset **catches** bugs. This is the opposite axis: scan the production engine + ruleset
over real, popular, **mostly-benign** open-source projects and rank rules by how **loudly** they
fire. On clean code, genuine vulnerabilities are rare relative to volume — so **finding-volume is a
false-positive proxy**, and the rules that fire hardest are the candidates to tighten before
shipping.

> **Why this matters here.** vygl is deliberately recall-first (~5× more findings than Semgrep CE),
> leaning on a downstream LLM verifier to absorb false positives. So *some* noise is by design. The
> goal of this benchmark is **not** to flag every loud rule — it's to surface the **outliers** whose
> noise is so extreme they'd overwhelm even the verifier and erode trust (alert fatigue, dashboards
> drowning in one rule) once these rules go to production. The rules are **not in production yet**;
> this is the pre-production safety pass.

Deterministic, reproducible, **LLM-free**. Run: `make noise-fetch && make noise`.

---

## 1. Corpora — mostly-benign real code

Per language: a mix of (a) mature **libraries/frameworks** where real vulns are vanishingly rare —
a pure noise signal — and (b) one real **application** that exercises framework request/DB/template
sinks. We deliberately do **not** use DVWA / NodeGoat / OWASP-Benchmark here: those are full of real
bugs and would legitimately light up injection rules, confounding the noise measurement.

| Lang | Corpora (scan subpath) |
|------|------------------------|
| Python | `requests`, `flask`, `fastapi`, `django` (`django/`) |
| Java | `spring-petclinic`, `guava` (`guava/src`), `commons-lang` (`src/main/java`) |
| JS+TS | `express`, `lodash` (`src`), `nest` (`packages`), `strapi` (`packages/core`) — scanned with **both** `rules/javascript` + `rules/typescript` |
| Go | `gin`, `logrus`, `gorm`, `minio` (`cmd`) |
| PHP | `laravel/framework` (`src/Illuminate`), `guzzle` (`src`), `monica` (`app`) |

Cloned `--depth 1` into gitignored `vendor/noise/<lang>/<name>` (the catalogue lives in the
`LANGS` dict in [`../benchmark/noise.py`](../benchmark/noise.py) — single source of truth, also
drives `--print-fetch`). The scanned `subpath` bounds large repos; the resolved commit SHA of each
clone is recorded in the report `meta.corpora[]` for reproducibility-by-record. Generated/minified/
vendored/test trees (`node_modules`, `dist`, `build`, `*.min.js`, `test*`, …) are excluded, and
files over 2 MB are skipped (`--max-target-bytes`) so a bundled blob can't dominate the signal.

## 2. Engine — production parity

Scans use the exact command `make parity` uses — `opengrep scan --taint-intrafile --no-strict` —
so the measured noise matches what production will see (taint rules behave differently without
`--taint-intrafile`). Engine resolves `--engine` → `$VYGL_NOISE_SEMGREP` → `opengrep` → `semgrep`.
The report header records `engine` + `engine_version`; **publish numbers from opengrep** — a
semgrep fallback is valid only for *relative* ranking. (`--taint-intrafile` is opengrep-only;
semgrep OSS runs taint rules intrafile by default, so the flag is omitted for the semgrep fallback —
parity-equivalent for intrafile taint.) Each language is scanned with its own `--config rules/<lang>`
(never the whole bundle against one language) for speed and correctness.

## 3. Metrics (per firing rule)

- **findings** — total matches for that `check_id`.
- **density** — `findings / KLOC`, normalized by the scanned physical lines of that rule's language
  (applied identically to every rule — the same fairness principle as `score.py`).
- **projects (breadth)** — distinct corpus repos the rule fired in. A rule firing across many
  unrelated repos is *broadly* noisy; one concentrated in a single repo/file is usually a localized
  idiom or a genuine bug, not a systemically noisy rule.
- **top_file_share** — largest share of a rule's findings in one file (file concentration).
- **static signals** (parsed from the rule YAML): `confidence`, `severity`, `mode` (taint vs
  pattern), `has_pattern_not` (any `pattern-not[-inside|-regex]` / `metavariable-pattern` guard),
  `broad_regex` (a top-level `pattern-regex`, or a name-like `metavariable-regex` matching
  `password|secret|token|api_key|…` — the "matches `password_history`" archetype).

### Score

```
conf_w  = {LOW:1.0, MEDIUM:0.6, HIGH:0.3}       taint_w  = 0.4 if taint else 1.0
sev_w   = {ERROR:1.0, WARNING:0.7, INFO:0.4}    notneg_w = 0.6 if has_pattern_not else 1.0
regex_w = 1.15 if broad_regex else 1.0
static  = conf_w * notneg_w * sev_w * regex_w * taint_w

volume  = log10(1+findings) + 2·log10(1+density)     # log-compressed so one file can't dominate
breadth = 0.5·(projects−1)                            # 0 if it fires in only one repo
concentr= 1 − top_file_share                          # reward pervasiveness over single-file
risk_score = round( (volume + breadth + concentr) · (0.5 + static) · 100 )
```

Volume is the spine; static signals modulate. At equal volume a LOW-confidence non-taint pattern
rule outranks a HIGH-confidence taint rule, but `(0.5 + static)` keeps a high-volume precise rule
from being zeroed out.

### Tags

- **SUPER_NOISY** — `density ≥` per-language P90 **and** `≥ 1.0/KLOC` **and** `projects ≥ 2` **and**
  `top_file_share ≤ 0.8` **and** `findings ≥ 15`. The headline list: broadly, pervasively loud.
- **HIGH_RISK_PROFILE** — non-taint **and** LOW confidence **and** no `pattern-not` **and** ERROR
  severity. The static archetype to pre-emptively tighten, surfaced even at moderate volume.
- **CONCENTRATED** — `top_file_share > 0.8`: almost all hits in one file → inspect that file
  (likely one pathological construct or a real bug), don't blanket-disable.
- **LOCALIZED** — single-repo high density → an idiom pervasive in one codebase; inspect, don't
  disable.

### Recommended action (deterministic)

`tighten (add pattern-not / metavariable-pattern)` · `gate behind verifier or convert to taint`
(non-taint injection/XSS/SSRF-class) · `downgrade severity` (ERROR+LOW) · `inspect single file` ·
`split or disable (extreme broad noise)`.

## 4. Output

- [`../benchmark/noise_report.json`](../benchmark/noise_report.json) — `meta` (engine + corpora w/
  SHA), `summary[]` per language, `totals`, and `rows[]` (one per firing rule, sorted by
  `risk_score`).
- [`../benchmark/noise_report.md`](../benchmark/noise_report.md) — per-language summary table, a
  ranked **Super-noisy** section, a **High-risk static profile** section, and a
  **Concentrated/Localized** appendix — each rule with its flags, top offending files, and action.

## 5. Reproduce

```bash
# install the prod engine (opengrep); semgrep is a fallback for relative ranking only
make noise-fetch        # shallow-clone the corpora into vendor/noise/
make noise              # scan + score -> benchmark/noise_report.{json,md}

# fast single-language smoke / re-score without rescanning:
python benchmark/noise.py --langs python
python benchmark/noise.py --langs python --from-cache
```

## 6. Caveats

- **Engine parity.** Numbers are only comparable within one engine; `--taint-intrafile` behaves
  differently across opengrep vs semgrep builds. The header records which engine produced the run.
- **Benign ≠ vuln-free.** Any real repo may carry a real bug that inflates one rule. Breadth gating
  (`projects ≥ 2`) routes true single-file vulns to CONCENTRATED/LOCALIZED, not SUPER_NOISY — but
  before acting on a top rule, confirm a hit isn't a genuine corpus vulnerability.
- **Corpus idioms.** A framework's pervasive idiom can make an otherwise-fine rule look noisy on one
  language; breadth across unrelated repos is the guard against over-reading a single codebase.
- **Volume ≠ precision.** This is a *proxy*. It ranks rules to review, not a ground-truth FP rate
  (that would need labelled data or the LLM-triage pass, which this benchmark deliberately omits).
