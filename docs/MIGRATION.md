# Migration guide: 0.4.0 → 0.5.0 release candidate

## If you only scan with the rules

Nothing is required. Rule ids are unchanged, no rule was removed or renamed, and the
engine command is the same:

```bash
opengrep scan --taint-intrafile --config rules/ path/to/code
```

What changed in `rules/`:

| Change | Rules | Detection effect | Evidence |
|---|---|---|---|
| New metadata key `vygl_spec` (a path to the rule's specification) | the 30 reviewed-pack rules | none. Engines ignore unknown metadata keys | identical findings on fixtures, semantic tests and the real-CVE corpus, both engines: `docs/evidence/parity-m1-vygl-spec-metadata.json`, `docs/evidence/parity-m2-vygl-spec-metadata.json` |
| Koa `ctx.get()` recognised as a request-header source | `vygl.javascript.koa.ssrf-request` | new findings where a header read through `ctx.get()` in middleware or a router callback reaches an outbound request | `docs/evidence/parity-contrib-koa-ctx-get.json`; CONTRIBUTING.md worked example |
| Positive-control probes corrected | `probes/pc_aiohttp_ssrf-outbound-request.py`, `probes/express_sqli_positive_control.js` | none on rules. The probes had never exercised the lines they claimed | EVIDENCE-LEDGER.md |

If your tooling rejects rules with unknown metadata keys, allow `vygl_spec` (and
`vygl_provenance`, which predates this release).

`manifest.json` keeps its contract (`version`, `semver`, `content_hash`, `rule_count`).
The content hash changed because rule files changed. The ruleset semver is in `VERSION`.

## If you run the repository's checks

| Before | Now | Why |
|---|---|---|
| `make parity` ran the engine and checked only the exit status | `make parity` runs `ingest/parity.py`. It lists every rule the production engine cannot load, and fails on any not recorded in `ingest/known-unloadable-opengrep.txt` (29 Java/Kotlin rules today) | under `--no-strict` opengrep silently drops rules it cannot parse |
| `make check` = lint, NOTICE, manifest, `semgrep --test` | adds knowledge contracts, pack lock and validation, generated-doc freshness, and the tooling tests (pytest) | the reviewed pack's claims are checked, not asserted |
| `ingest/lint.py` | also checks that `metadata.vygl_spec` names an existing spec | a dangling pointer would break `vygl-rules inspect` |

## If you reproduce the real-CVE benchmark

`benchmark/score_cve.py` is now scorer v2 (`vygl-rules.cve-scorer/2.1`). It records
explicit scan states, verifies acquisition, maps sites through the fix, and reports
site-level results and unresolved cases. Scorer v1 is kept unchanged as
`benchmark/score_cve_v1.py`, so earlier numbers can be reproduced. The v1→v2 changes per
case are explained by `benchmark/compare_v1_v2.py`. Numbers that v2 superseded are listed
in `docs/EVIDENCE-LEDGER.md`, with the old value kept in the row.

## New, and optional

- The `vygl-rules` Python package and CLI (`pip install -e .`): discover, inspect,
  scan, evidence, assess, investigate, validate-repair, export, pack, knowledge, docs,
  serve (MCP over stdio). No model provider is needed; see [USAGE.md](USAGE.md).
- Versioned contracts (`vygl_rules/contracts/*.v1.schema.json`), knowledge records
  (`knowledge/`) and the reviewed pack (`packs/reviewed/`) with its lock and validation
  record.
- The investigation-evaluation runner and protocol (`docs/eval/PROTOCOL.md`,
  `benchmark/eval/`).

## Versions

| Thing | Version | Where |
|---|---|---|
| Ruleset | 0.4.1 (patch: rule edits only) | `VERSION`, `manifest.json` |
| Tooling package | 0.5.0rc1 | `vygl_rules/__init__.py` |
| Reviewed pack | 0.1.0-rc.1, identified by its lock digest | `packs/reviewed/pack.yaml`, `pack.lock.json` |
| Contracts | `/1` | `schema` field of every record |

## Deprecation rules (from this release on)

- **Rule ids are permanent.** An id is never renamed or reused. A rule that is replaced
  keeps its id until it is removed.
- **Removing a catalog rule** takes one minor release of notice. The rule first gets
  `metadata.deprecated: {since: <version>, reason: <text>, replacement: <rule id or null>}`,
  and is listed here. It is removed in a later minor release, and its id stays reserved.
- **Leaving the reviewed pack** means a disposition change in `packs/reviewed/pack.yaml`
  with a reason, plus a new lock. The rule stays in the catalog.
- **Contracts.** A `/1` schema changes only compatibly: new optional fields. A
  breaking change is published as `/2`, and readers accept both for at least one minor
  release.
- **CLI.** Commands and flags documented in USAGE.md are removed only after a release in
  which they print a deprecation warning.
