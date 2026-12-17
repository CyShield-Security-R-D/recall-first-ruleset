<div align="center">

# Recall-first ruleset

### Replication package for *Separating Recall from Precision in Static Application Security Testing: An Evaluation of Recall-First Rules with Language Model Verification*

Sarah Ali, Jana El Feky, Mohamed Amgad, Ahmed Saafan and Amr Elmougy · preprint, December 2026

**2,070** rules · **15** languages · **223** CWEs · intra-file taint · MIT licence

<br>

![Rules](https://img.shields.io/badge/rules-2%2C070-2563eb?style=flat-square)
![Languages](https://img.shields.io/badge/languages-15-0ea5e9?style=flat-square)
![Edition](https://img.shields.io/badge/edition-high--sensitivity-7c3aed?style=flat-square)
![Engine](https://img.shields.io/badge/engine-OpenGrep%20·%20Semgrep--compatible-64748b?style=flat-square)
![Licence](https://img.shields.io/badge/licence-MIT-16a34a?style=flat-square)

</div>
---

## ✦ Replication package

This repository accompanies the preprint *Separating Recall from Precision in Static Application Security Testing: An Evaluation of Recall-First Rules with Language Model Verification* (December 2026). It holds the recall-first
ruleset in the two editions the preprint evaluates, both scorers, the advisory datasets, the
pre-registered held-out protocol with its sample and selection record, the run records and the
verifier reproduction harness. This branch holds the **high-sensitivity edition**; the low-noise edition is on the [`low-noise`](../../tree/low-noise) branch.

The ruleset was developed as `vygl-rules`, the SAST ruleset of the Vygl platform. The Python
package, the rule metadata and most documents keep that name and call the two editions Vygl
Sense and Vygl Focus.

| Edition in the preprint | Branch | Rules | Called here | Rule logic identical to |
|---|---|---|---|---|
| High-sensitivity, version 0.4.1 | `main` | 2,070 | Vygl Sense | `3c961c8`, as evaluated (all 2,070 rules) |
| Low-noise, version 0.4.1 low-noise | `low-noise` | 2,065 | Vygl Focus | the protocol's repaired configuration B′ (`6d93193`); `14fd961`, as evaluated, with the patch below |

The commit hashes the preprint cites belong to the development history, which is not published;
the table says which of them the rules here match, compared rule by rule after parsing, so
comments do not count. To scan with the low-noise edition exactly as evaluated (`14fd961`),
apply [`low-noise-as-evaluated-14fd961.patch`](docs/eval/precision-audit-2026-11/low-noise-as-evaluated-14fd961.patch)
to the `low-noise` branch with `git apply`: it restores the earlier form of the two Node.js
`child-process-command-injection` rules that B′ extended. The earlier versions the preprint
reports (0.2.1, 0.3.0, 0.4.0) are not included.

| Preprint | Where |
|---|---|
| Ruleset and its composition (§III, Table 1) | `rules/`, [STATS.md](STATS.md) |
| Detection knowledge bases (§III-A) | [docs/research/](docs/research/) |
| Rule ingestion, licence gate and provenance (§III-C, §IX) | `ingest/`, [ATTRIBUTION.yaml](ATTRIBUTION.yaml), [docs/provenance/INVENTORY.md](docs/provenance/INVENTORY.md) |
| Benchmark applications (§V-A1, §V-B) | [docs/BENCHMARKS.md](docs/BENCHMARKS.md), `benchmark/` |
| Advisory dataset, 401 entries (§V-A3) | `benchmark/groundtruth/cve/` |
| Scorers v1 and v2 (§V-A5, §V-A6, Table 24) | `benchmark/score_cve_v1.py`, `vygl_rules/eval/` |
| Held-out protocol, seed, sample and selection funnel (§V-C3) | [HELDOUT-PROTOCOL.md](docs/eval/precision-audit-2026-11/HELDOUT-PROTOCOL.md), `docs/eval/precision-audit-2026-11/heldout-h1/` |
| Held-out results, verifier runs, precision audit, parity check (§V-C3, §V-F7, §V-G2) | [RESULTS.md](docs/eval/precision-audit-2026-11/RESULTS.md), [research/PRECISION-AUDIT.md](research/PRECISION-AUDIT.md) |
| Advisory study and the verifier on fixing commits (§V-C2, §V-F3) | [research/RECALL-LOOP.md](research/RECALL-LOOP.md), `benchmark/runs/` |
| Production study and failure-mode taxonomy (§V-C1, §V-E, §V-G) | [research/HELDOUT-VALIDATION.md](research/HELDOUT-VALIDATION.md) |
| Verifier reproduction harness (§IV, §IX) | [research/e2e-harness/](research/e2e-harness/) |

Not included: the production repositories and their per-finding labels. They are the authors'
organisation's in-house code, and the production study is reported as totals per weakness
class. To cite this work, see [CITATION.cff](CITATION.cff).

**vygl-rules** began as a recall-first static-analysis ruleset for the
[Vygl](https://app.vygl.io) platform: taint rules whose sources are anchored to real
request and handler contexts, meant to feed a downstream verifier that removes the false
positives recall-first tuning produces. This release candidate adds a second layer. Rules
in a **reviewed pack** carry explicit, versioned knowledge: what a match observes, which
security conditions it establishes, what context would settle the rest, which mitigations
count, and how to check a repair. A small **portable tool** uses that knowledge in three
settings: a scanner with AI assistance, rules used by an AI agent, and AI verification.
None of them needs a model provider. The direction and its boundaries are in
[ROADMAP.md](ROADMAP.md); what was built and checked is in
[docs/IMPLEMENTATION-RECORD.md](docs/IMPLEMENTATION-RECORD.md).

## ✦ What is in this release, and what backs it

| Part | Status | Evidence |
|---|---|---|
| **Catalog** (Vygl Sense): 2,070 rules, 15 languages, 223 CWEs | stable rule ids. All 2,070 pass `semgrep --test --strict` on semgrep 1.165.0 (the CI pin); on 1.177.0 one Solidity rule fails. 29 Java/Kotlin rules do not load on opengrep 1.25.0, which production drops silently | `make check`, `make parity`, [STATS.md](STATS.md) |
| **Reviewed pack**: 30 rules (Python and JS/TS × SQL injection, SSRF, path traversal) | each rule has a specification, semantic tests that pass on opengrep and semgrep, and a review record. **Every review is the authoring AI agent's self-review; none is independent human review** | [packs/reviewed/](packs/reviewed/pack.yaml), [docs/pack/](docs/pack/README.md), `vygl-rules pack check` |
| **Knowledge**: 3 class records, 30 specifications, 6 repair examples | contracts validated; references resolved; repair examples verified to fail on the vulnerable code and pass on the repair | `vygl-rules knowledge check`, `vygl-rules pack test` |
| **Tooling** `vygl-rules` 0.5.0rc1 | discover, inspect, scan, evidence, assess, investigate, validate-repair, export (SARIF), MCP server. Tested offline | [docs/USAGE.md](docs/USAGE.md), `make tooling-test` |
| **AI verification** | The platform verifier (production prompt) was measured in November 2026 on 252 held-out CVEs with two models: precision rose by about ten points, 8 to 18 real detections were lost, F1 did not improve. The investigation protocol of this release has **not** been run | [RESULTS.md](docs/eval/precision-audit-2026-11/RESULTS.md), [docs/eval/PROTOCOL.md](docs/eval/PROTOCOL.md) |
| **Evaluation** | CVE detection scorer v2; investigation runner, cases and frozen configurations. The live run awaits the owner's authorisation | [benchmark/eval/](benchmark/eval/README.md), [docs/EVIDENCE-LEDGER.md](docs/EVIDENCE-LEDGER.md) |
| **Licence** | MIT ([LICENSE](LICENSE)), copyright CyShield. Rules and test files taken from upstream keep their MIT or Apache-2.0 licence, which is compatible; `make licence-check` (also in CI) enforces this | [docs/LICENSE-REVIEW.md](docs/LICENSE-REVIEW.md), [NOTICE](NOTICE) |

## ✦ How it compares (November 2026)

We tested vygl-rules next to two excellent, widely used open rulesets, Semgrep's community
rules and GitLab's SAST rules, on **252 real CVEs that none of the rulesets had been tuned
on**. Each CVE is scanned before and after the maintainers' fix. We are grateful to both
projects: this ruleset runs on their rule format and includes 165 rules vendored from
GitLab's repository.

| Ruleset | CVEs detected (of 252) | Detected, and quiet after the fix | Findings on 12 of our own codebases |
|---|--:|--:|--:|
| **Vygl Sense** (this branch, 0.4.1) | 75 | 31 | 12,491 |
| **Vygl Focus** (branch [`low-noise`](../../tree/low-noise)) | 72 | 34 | 897 |
| Semgrep community rules | 42 | 17 | 460 |
| GitLab SAST rules | 22 | 9 | 453 |

- **Two editions of the same catalog.** *Vygl Sense* is the high-sensitivity edition: a rule
  fires wherever a function parameter can reach a dangerous call. *Vygl Focus* is the
  low-noise edition produced by a precision audit: the same rules, firing only where the code
  shows the framework and the user input are really there. Focus is the sensible default;
  Sense suits a deep review with an AI verifier behind it.
- **Where the others do better.** Semgrep's rules detect more cross-site scripting (13 of 41
  cases against 7) and slightly more in PHP (6 of 32 against 4 and 5). The rulesets largely find different things, so they
  complement each other.
- **Scope.** vygl-rules covers application code by design; infrastructure-as-code is left to
  Checkov, which the Vygl stack runs alongside it.
- **Please read these numbers with their limits.** No ruleset detects most of the CVEs (ours
  about one in three of those a pattern tool could see). Ground truth was labelled by a
  model, twice and independently, and has not yet been checked by a person. Semgrep's rules
  were pinned to June 2026 and GitLab's to November 2026. The comparison uses each project's
  free rules only.

Method, per-case data, the protocol written before the test, and the full tables including
the LLM verifier results:
[docs/eval/precision-audit-2026-11/RESULTS.md](docs/eval/precision-audit-2026-11/RESULTS.md).

### Running Vygl Focus or Vygl Sense

Both editions are plain rule directories for [opengrep](https://github.com/opengrep/opengrep)
(or semgrep). Pick the edition by branch:

```bash
# Vygl Focus — low-noise edition (branch low-noise)
git clone --branch low-noise https://github.com/CyShield-Security-R-D/recall-first-ruleset.git vygl-focus
opengrep scan --taint-intrafile --config vygl-focus/rules/ path/to/code

# Vygl Sense — high-sensitivity edition, 0.4.1 (branch main)
git clone --branch main https://github.com/CyShield-Security-R-D/recall-first-ruleset.git vygl-sense
opengrep scan --taint-intrafile --config vygl-sense/rules/ path/to/code
```

Useful variations, the same for either edition:

```bash
# one language only, JSON output for a pipeline or a verifier
opengrep scan --taint-intrafile --json --config vygl-focus/rules/python/ path/to/code > findings.json

# the settings used in the measurements above (benchmark/score_cve.py)
opengrep scan --json --no-strict --x-ignore-semgrepignore-files --no-git-ignore \
  --timeout 30 --max-target-bytes 1000000 --dataflow-traces --taint-intrafile \
  --config vygl-focus/rules/ path/to/code

# on the semgrep engine (the measurements above used opengrep)
semgrep scan --config vygl-focus/rules/ path/to/code
```

`--taint-intrafile` matters: without it the taint rules follow data only within a single
function. Very large generated or vendored files (bundled JavaScript, for example) can make
a scan slow; exclude them with `--exclude`. A step-by-step [tutorial](docs/TUTORIAL.md) covers
installing opengrep, narrowing a scan, JSON and SARIF output, leaving out the audit rules, CI
and the measurement settings, with every command tested.

## ✦ Quick start

Scanning needs only an engine. Nothing changed for existing users:

```bash
opengrep scan --taint-intrafile --config rules/ path/to/code                       # the whole catalog
opengrep scan --taint-intrafile --config rules/python/flask/sql-injection.yaml app/  # one rule
```

The tooling is a small Python package. It sends nothing anywhere unless you name a
provider:

```bash
python3 -m pip install -e .
vygl-rules discover path/to/app --pack reviewed          # which reviewed rules apply, and why
vygl-rules investigate path/to/app --pack reviewed -o out/   # findings, evidence, assessments, SARIF, report
vygl-rules inspect vygl.python.flask.sql-injection       # what the rule knows and does not know
vygl-rules validate-repair vygl.python.flask.sql-injection --candidate fix.py
```

Setup, the three usage modes and model providers (optional; Anthropic SDK or any
chat-completions endpoint) are covered in [docs/USAGE.md](docs/USAGE.md). A clean-checkout
reproduction of everything below is in [docs/REPRODUCE.md](docs/REPRODUCE.md).

## ✦ What has been measured

### Real-CVE detection (development corpus)

401 CVEs, each with a vulnerable commit and its fix, across 9 ecosystems; 319 in scope.
Scorer v2 (explicit scan states, verified acquisition, site mapping through the fix) run
on 2026-09-23 ([run record](benchmark/runs/2026-09-23-baseline-v2/)):

| n = 319 | vygl-rules 0.4.1, now Vygl Sense (opengrep `--taint-intrafile`) | semgrep-rules (semgrep) |
|---|--:|--:|
| Defect detected at the annotated site | **121** (37.9%) | 73 (22.9%) |
| … and silent at the fixed site (discriminated) | **71** (22.3%) | 42 (13.2%) |
| Site-level precision / F1 | 65.1% / **49.5%** | 66.4% / 34.4% |
| Cases unresolved (partial scans, umbrella CWEs) | 16 | 4 |

Read with these limits:

- This is **development evidence**. The corpus was inspected and used to change rules.
- It compares **deployed stacks**: each ruleset runs on its own engine.
- Paired exact McNemar tests favour vygl-rules (detection p ≈ 6e-8, discrimination
  p ≈ 5e-6). They say nothing about unseen projects.
- The **reviewed pack alone** detects the defect in 2 of the 43 cases in its cells. The
  whole catalog detects 19, mostly through its LOW-confidence `-audit` rules. The pack is
  precise and narrow, and investigation is what has to recover the rest
  ([docs/pack/README.md](docs/pack/README.md)).

Rescored on 2026-11-22 after a scorer correction (TypeScript files had been scanned without
the JavaScript rules that run on them): Vygl Sense 123 detected, Vygl Focus 132, semgrep-rules
75. Both vygl figures are in-sample; the held-out comparison is in *How it compares* above.

Superseded and reproduced figures from earlier write-ups are tracked claim by claim in
the [evidence ledger](docs/EVIDENCE-LEDGER.md).

### Investigation and AI verification

**The platform verifier** was measured in November 2026 on 252 held-out CVEs and on the
development corpus with two models (glm-5.3-flash and qwen3.8-27b): it raised precision from
about 60% to about 71% and discarded 8 to 18 real detections, so F1 did not improve
([RESULTS.md](docs/eval/precision-audit-2026-11/RESULTS.md)).

**The investigation of this release is not measured yet.** The protocol fixes the questions, arms, budgets, primary outcome,
decision rules and sample sizes before any outcome is seen
([PROTOCOL.md](docs/eval/PROTOCOL.md)). On 86 development findings, the deterministic
assessor (no model) leaves every finding `unresolved`: it never dismisses one and never
confirms one. The exact command for the first live run and its offline resource estimate
(1,032 calls, about $52–$430) are in [benchmark/eval/README.md](benchmark/eval/README.md).
A benchmark win would still not make automatic suppression safe. That is outside this
release.

### Historical results (before 0.5; not re-run)

The head-to-head tables of earlier releases were measured on development sets the
ruleset was tuned against: OWASP Benchmark 93% vs 88%, NodeGoat 6/7 vs 3/7, DSVW 9/14 vs
5/14, DVWA 11/24 vs 7/24, DVBank Lab 29/53 vs 17/53, plus a verifier that cut the OWASP
per-finding false-positive rate from 81% to 73%. They are kept, with their methodology and
caveats, in [docs/BENCHMARKS.md](docs/BENCHMARKS.md) and
[docs/DVBLAB-COMPARISON.md](docs/DVBLAB-COMPARISON.md). This release did not re-check
them; the ledger marks them *unresolved*.

## ✦ Limits

- **Intra-file taint only.** A flow that crosses files is invisible to every rule. Evidence
  collection navigates textually and records what it could not resolve.
- **Passing fixtures show behaviour on examples, not soundness.** The same goes for
  semantic tests. Documented false negatives and false positives are pinned as
  `todoruleid`/`todook` tests, which fail if they quietly start passing.
- **Recall-first catalog.** Many catalog rules, especially the `-audit` companions, report
  broadly by design (about 12,500 findings on 1.7 million lines of our own code). They need investigation, human or assisted, before anyone acts on
  them.
- **Loading is not parity.** opengrep and semgrep differ on some taint cases. The pack
  records engine-specific expectations.
- **Missing evidence is unknown, not safe.** Nothing in the tooling turns an absence of
  evidence into a `not_vulnerable` verdict.

## ✦ How it is engineered

- **Dataflow-first.** Injection-class rules use `mode: taint`, with source, sink and
  sanitizer inventories from per-language detection knowledge bases
  ([docs/research/](docs/research/)) built from OWASP, CWE and framework documentation.
- **Contract-checked.** [`ingest/lint.py`](ingest/lint.py) mirrors the platform's engine
  validator. [`ingest/parity.py`](ingest/parity.py) checks that the production engine
  actually loads each rule.
- **One fact, one place.** Rule logic lives in the rule. Class-level security facts live in
  `knowledge/classes/`, and rule-specific facts in `knowledge/specs/`. The reference pages
  in `docs/pack/` and `docs/knowledge/` are generated from them (`vygl-rules docs`).
- **Measured changes.** A descriptive rule change must leave detections identical on
  fixtures, semantic tests and the CVE corpus. A logic change is measured
  (`benchmark/rule_parity.py`, records in [docs/evidence/](docs/evidence/)).
- **Gap-checked against Semgrep's fixtures.** `make gap` runs vygl over semgrep-rules'
  own security fixtures, used as an oracle. It drove 193 rules. At the line level vygl
  still misses about 34% of what Semgrep catches there. The report itself is not published,
  because it lists Semgrep's rule paths; `make gap` rebuilds it from a local semgrep-rules
  checkout. The rules were written here; their test fixtures
  were rewritten from scratch in November 2026 on branch `low-noise`, and are
  still to be carried to this branch.

## ✦ Repository layout

```
rules/<lang>/<framework>/<name>.{yaml,<ext>}  one rule per file + its paired fixture
knowledge/classes/   class records: conditions, mitigations, repair strategies
knowledge/specs/     one specification per reviewed rule; knowledge/tests/: semantic tests
packs/reviewed/      the reviewed pack: pack.yaml, pack.lock.json, validation.json
vygl_rules/          the portable tool (CLI, library, contracts, providers, MCP server)
examples/            demo apps (three usage modes) and repair examples
benchmark/           CVE detection scorer + runs; eval/ investigation evaluation
ingest/              lint, parity gate, stats, NOTICE, version, provenance inventory
docs/                USAGE, REPRODUCE, MIGRATION, pack/ and knowledge/ (generated), eval/,
                     EVIDENCE-LEDGER, IMPLEMENTATION-RECORD, LICENSE-DECISION, provenance/
```

## ✦ Versioning

| | Version | Source |
|---|---|---|
| Ruleset | `0.4.1+<content hash>` | [`VERSION`](VERSION), `manifest.json` (`make version`; CI fails if stale) |
| Tooling | 0.5.0rc1 | `vygl_rules/__init__.py` |
| Reviewed pack | 0.1.0-rc.1 plus a digest over its rules, specs, knowledge, tests and contracts | `packs/reviewed/pack.lock.json` |

The ruleset `content_hash` is a SHA-256 over every rule YAML. It changes if and only if
rule content changes, and the platform's per-org rule seeder uses the version string to
decide when to re-seed. Rule ids are permanent. Deprecation rules and the 0.4 → 0.5 changes
are in [docs/MIGRATION.md](docs/MIGRATION.md).

## ✦ How it ships into Vygl

The `rules/` tree is bundled into the Vygl worker image at `OPENGREP_RULES_DIR`. The engine
auto-detects per-language subdirectories and the org seeder imports each rule. No engine
changes are required. The knowledge layer and the tooling are optional and have no
dependency on the platform.

## ✦ Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) explains how to add a rule, or correct a rule or its
knowledge, with a regression test. It includes a worked example (Koa `ctx.get()` as an
SSRF source) whose evidence is committed.

## ✦ Provenance and licensing

In December 2024 Semgrep relicensed its registry under terms that **forbid use in a
competing product**, and OpenGrep's fork inherited a Commons-Clause restriction. So there
is no permissive Semgrep ruleset to build on. Most of vygl-rules was written for this
project: **1,856 rules written here** and **214 drawn from permissive upstreams** (165 from
GitLab's SAST rules, MIT or Apache-2.0 per file; 49 from 0xdea's rules, MIT), each tracked in
[`ATTRIBUTION.yaml`](ATTRIBUTION.yaml) and [`NOTICE`](NOTICE).

vygl-rules is released under the **MIT License** ([LICENSE](LICENSE)). A full licence
review in December 2026 ([docs/LICENSE-REVIEW.md](docs/LICENSE-REVIEW.md)) found:

- **Rule text is original or permissively licensed.** The 1,856 rules written here show no
  copied text (7.4% of pattern lines match a semgrep-rules pattern line, the level expected
  for the same API names). Ten audit-tier variants of vendored GitLab rules reuse GitLab's
  MIT-licensed message text. The 193 `make gap` rules were written using semgrep-rules' test
  files as a reference; compared line by line, no rule text was copied.
- **Test files.** 125 test files are kept from upstream (48 0xdea and 22 GitLab, MIT;
  19 gosec, 33 Bandit and 3 eslint-plugin-security, Apache-2.0). Each is listed in
  [`ATTRIBUTION.yaml`](ATTRIBUTION.yaml) and keeps its upstream header; the Apache-2.0 ones say
  how they were changed. Every other test file was written here: 297 that shared lines
  with semgrep-rules' test files or carried LGPL-3.0 headers were rewritten from the rule alone,
  without access to the replaced files.
- **Rules taken from upstream keep their licences:** 188 MIT (139 GitLab, 49 0xdea) and 26
  Apache-2.0 (Go rules GitLab adapted from gosec, each keeping gosec's header and a change
  note), with texts in [`THIRD-PARTY-LICENSES/`](THIRD-PARTY-LICENSES) and notices in [`NOTICE`](NOTICE).
- **No upstream code is quoted** in the CVE ground truth or the evaluation records, compressed
  run records included; entries give a path, line numbers, a hash and a note in the authors' own
  words. `make licence-check`, run in CI, fails on any of the above.
- **Open questions for counsel** are listed in the review: the use of semgrep-rules' test files as
  a reference, and reliance on GitLab's per-file MIT grants.

This repository starts from a single commit. Its development history, which still holds the
replaced test files, excerpts and paths, is not published; commit hashes cited in the
documentation, probes and evaluation scripts refer to that history.

<div align="center">
<br>
<sub>Rules · knowledge · evidence. Measured where measured, and labelled where not.</sub>
</div>
