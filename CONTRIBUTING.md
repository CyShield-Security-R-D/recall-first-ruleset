# Contributing

This repository has two layers with different bars:

- **The catalog** (`rules/`, about 2,070 rules). A rule needs a paired fixture, a clean
  lint, and a passing `semgrep --test`. That shows the rule behaves as its fixture says.
  It says nothing about soundness.
- **The reviewed pack** (`packs/reviewed/`, 30 rules). Each rule also has a
  specification (`knowledge/specs/`) tied to a class record (`knowledge/classes/`),
  semantic tests on both engines, and a review record. The pack's identity and
  validation are locked. See [docs/pack/README.md](docs/pack/README.md).

"Reviewed" means only what the review record says. Every review so far is the authoring
agent's own review (`reviewer_kind: author-self`); none is independent human
validation. Do not describe self-review, or review by another model, as independent.

## Setup

```bash
python3 -m pip install -e '.[dev]'     # pyyaml, jsonschema, pytest
opengrep --version                      # 1.25.0 (production mode: --taint-intrafile)
semgrep --version                       # CI pins 1.165.0; 1.177.0 also used here
node --version                          # >= 22.18, only for the JS/TS repair examples
```

No model provider, credentials or network access are needed for anything in this guide.

## Adding or changing a catalog rule

```bash
$EDITOR rules/<lang>/<framework>/<name>.yaml rules/<lang>/<framework>/<name>.<ext>
python3 ingest/lint.py rules/<lang>/<framework>
semgrep --test --strict --config rules/<lang>/<framework> rules/<lang>/<framework>
make version                            # manifest.json (content-addressed bundle version)
make parity                             # production engine must load it
```

Rule ids are stable. Never rename or reuse an id; deprecation is described in
[docs/MIGRATION.md](docs/MIGRATION.md).

## Correcting a pack rule or its knowledge

Separate what the rule observes (spec: `observation`, `limitations`, `conditions`) from
what is true of the vulnerability class (class record). One fact lives in one place;
`vygl-rules docs` generates the reference pages from both.

Each change follows the same order: **regression test first**, then the change, then
measurement.

1. Write the test that shows the problem: `ruleid:`/`ok:` in the rule's semantic tests
   (`knowledge/tests/<rule-id>/`), or in its fixture. It must fail before the change.
   A known problem you are *not* fixing becomes `todoruleid:`/`todook:` plus a
   `limitations` entry naming the test. The runner fails a `todo` annotation that has
   silently started passing, so limitations cannot go stale.
2. Make the change.
3. Run the rule's tests on both engines: `vygl-rules pack test --rule <id>`.
4. Measure detection changes on fixtures, semantic tests and the real-CVE corpus with
   `benchmark/rule_parity.py`. For descriptive-only changes, add `--require-identical`.
5. Update the spec: `revision`, `observation`, `limitations`, and a new `review` entry
   that says who reviewed it and what was checked.
6. Regenerate and check: `make version`, `vygl-rules pack test` (writes
   `packs/reviewed/validation.json`), `vygl-rules pack lock`, `make pack-check`,
   `vygl-rules docs`, `make tooling-test`.

## Worked example: Koa `ctx.get()` as an SSRF source

This change was made on 2026-09-23 with the steps above. Its evidence is committed.

**Problem.** `vygl.javascript.koa.ssrf-request` treated `ctx.request.get(name)` (a
request header) as attacker-controlled, but not Koa's alias `ctx.get(name)`. Spec
revision 1 recorded this as a false-negative limitation, pinned by a `todoruleid:` line
in `knowledge/tests/vygl.javascript.koa.ssrf-request/shapes.js`.

**1. Regression tests first.** The `todoruleid:` became `ruleid:`, and a second handler
(`/mirror`) was added. The fixture gained `/fetch-header`. The design choice also got an
`ok:` guard: a naive fix would make *any* `x.get()` inside *any* single-parameter arrow
function a source. So both files gained a single-parameter helper that calls `.get()` on
a `Map`, which must stay quiet. Before the fix:

```
$ vygl-rules pack test --rule vygl.javascript.koa.ssrf-request
FAIL vygl.javascript.koa.ssrf-request: ['opengrep: ssrf-request.js: line 51: expected a finding (ruleid), none',
  'opengrep: shapes.js: line 25: ...', 'opengrep: shapes.js: line 32: ...', 'semgrep: ... (same three lines)']
pack test: 0/1 rules pass
```

**2. The change** (`rules/javascript/koa/ssrf-request.yaml`): a second source branch.
`$CTX.get($H)` counts only inside two-parameter middleware and router callbacks, not in
every single-parameter function in a Koa file.

**3. After:**

```
$ vygl-rules pack test --rule vygl.javascript.koa.ssrf-request
pack test: 1/1 rules pass; record not written (--no-write)
```

**4. Measurement** (`docs/evidence/parity-contrib-koa-ctx-get.json`), with the old rule
frozen as a copy:

```
python3 benchmark/rule_parity.py --before OLD_RULES_DIR --after-dir NEW_RULES_DIR --cve \
    --label 'Contribution example: Koa ctx.get() as an SSRF source (spec revision 2)' \
    --out docs/evidence/parity-contrib-koa-ctx-get.json
```

| Targets | opengrep 1.25.0 | semgrep 1.177.0 |
|---|---|---|
| fixture (1 file) | 6 → 7: +1 at `ssrf-request.js:51` | 6 → 7, same line |
| semantic tests (2 files) | 3 → 5: +2 at `shapes.js:25` and `:32` | 3 → 5, same lines |
| real-CVE corpus (240 JS/TS files) | 0 → 0 | 0 → 0 |

The only differences are the three intended regression lines. Nothing was removed, and
both `ok:` guards stay quiet. The tool prints `DIFFERENT` because this is a logic change,
so it is measured rather than required to be identical.

**5. Knowledge.** Spec revision 2 changes the observation statement. The limitation now
describes what is still excluded (single-parameter helpers) and why. A new
`author-self` review entry records the checks and the evidence file.

**6. Regenerated:** `manifest.json`, `packs/reviewed/validation.json`,
`packs/reviewed/pack.lock.json`, `docs/pack/rules/vygl.javascript.koa.ssrf-request.md`.

What this example does **not** show: that `ctx.get()` flows in real Koa applications are
now caught at scale. The corpus has no Koa SSRF case for this rule, so the measurement
shows the change stays local. It does not show that recall improved.

## Adding evaluation cases

Case sets follow `vygl.eval-cases/1` (`benchmark/eval/cases/`). Held-out cases must be
project-disjoint from `benchmark/groundtruth/cve/`, use full trees, and be labelled by a
human who is not the evaluated system's author. The procedure is in
[benchmark/eval/README.md](benchmark/eval/README.md). Never tune rules, prompts or
knowledge on held-out cases.

## Before you open a pull request

- `make check` passes: lint, NOTICE, manifest, knowledge, pack lock and validation,
  generated docs, tooling tests, and strict rule tests. `make parity` needs opengrep.
- Detection changes come with a parity record, and descriptive changes come with an
  identical one.
- Claims in docs point to a command or file (see [docs/EVIDENCE-LEDGER.md](docs/EVIDENCE-LEDGER.md)).
- Vendored material keeps its licence and attribution (`ATTRIBUTION.yaml`,
  `make notice`). Do not add material whose licence you have not checked. Original work is
  released under the MIT License ([LICENSE](LICENSE)); a rule or test file taken from
  upstream is listed in `ATTRIBUTION.yaml`, and `make licence-check` (also run in CI) fails
  otherwise ([docs/LICENSE-REVIEW.md](docs/LICENSE-REVIEW.md)).
