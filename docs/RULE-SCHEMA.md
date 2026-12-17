# Rule schema & conventions

Every rule in `rules/` must satisfy this contract. `make lint` enforces all of it.
The structural half is a **literal port of Vygl's `_validate_rule`**
(`api/src/vigil_api/services/rule_parser.py`) and the engine's inline validator
(`shared/src/vigil_shared/engines/opengrep.py`), so a rule that lints clean here is
guaranteed to survive Vygl seeding instead of being **silently dropped** in prod.

## File layout

- **One rule per file.** `rules/<lang>/<category>/<name>.yaml`.
- A **paired test fixture** lives beside it: `rules/<lang>/<category>/<name>.<ext>`
  (same basename, language-appropriate extension).
- `<lang>` must be one of the exact engine directory names:
  `python javascript typescript java go ruby php csharp rust swift kotlin scala c cpp solidity`.

## Required rule fields (hard contract — drop if missing)

| Field | Rule |
|-------|------|
| `id` | `vygl.<lang>.<category>.<name>`, lowercase, becomes `Rule.slug` (≤255 chars, keep short/stable) |
| `languages` | non-empty list |
| `message` | non-empty string |
| `severity` | exactly one of `ERROR` / `WARNING` / `INFO` (→ high/medium/low in Vygl) |
| pattern | one of `pattern` / `patterns` / `pattern-either` / `pattern-regex`, **or** `mode: taint` with both `pattern-sources` and `pattern-sinks` |

Additional structural rules (all enforced):
- `patterns`, `pattern-either`, `pattern-sources`, `pattern-sinks`, `pattern-propagators` must be **lists**, never mappings.
- **No `null` anywhere in the rule tree.** A bare key like `patterns:` parses to `null` and the rule is dropped. Never leave empty keys.

## Required metadata block

```yaml
metadata:
  cwe: ["CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')"]
  owasp: ["A03:2021 - Injection"]
  confidence: HIGH            # HIGH | MEDIUM | LOW
  category: security
  subcategory: [injection]    # optional; feeds Vygl labels
  technology: [python, flask] # optional; feeds Vygl labels
  references:
    - "https://owasp.org/Top10/A03_2021-Injection/"
    - "https://cwe.mitre.org/data/definitions/78.html"
  # --- provenance (project-specific, required) ---
  vygl_provenance: net-new   # net-new | vendored
  # when vendored, also:
  # vygl_source: gitlab-sast-rules
  # vygl_source_id: <upstream rule id>
  # vygl_license: MIT
```

- `cwe` and `owasp` are **lists**. `cwe` entries use the `CWE-NNN: <title>` form so Vygl's
  `utils/category.py` regex can derive the finding category.
- `confidence` ∈ `HIGH | MEDIUM | LOW`.
- `vygl_provenance` ∈ `net-new | vendored`. If `vendored`, `vygl_source`,
  `vygl_source_id`, and `vygl_license` are required, and the source/license must
  appear in `ATTRIBUTION.yaml`.

## Test fixture annotations (`semgrep --test`)

In the fixture, annotate the line **immediately above** the offending code:

- `# ruleid: <rule-id>` — a finding **must** appear on the next line (true positive).
- `# ok: <rule-id>` — a finding **must not** appear (true negative).
- `# todoruleid:` / `# todook:` — known-failing expectations that don't fail the suite (track coverage gaps).

Use the language's comment syntax (`#`, `//`, `/* */`). Every rule needs **≥1 `ruleid:`** and
should have **≥1 `ok:`** so we measure both recall and precision per rule.

## Prefer taint mode for dataflow bugs

The Vygl engine runs `--taint-intrafile` and renders dataflow traces in the UI.
For injection / SSRF / path-traversal / deserialization / XSS, write `mode: taint`
rules with `pattern-sources` + `pattern-sinks` (+ optional `pattern-propagators` /
`pattern-sanitizers`). Reserve single-pattern rules for "dangerous API present",
config, and crypto checks.

## Anchor taint sources (unanchored-source lint check)

A taint source rooted at a *free* metavariable member/subscript — `$X.$F`,
`$REQ.body`, `$CTX.query.$F`, `$NS.$ATTR`, `$ARGV[$I]` — matches *every* property
access or subscript in a file, so taint mode collapses into "sink present"
matching (recall-first in name only, an FP factory in practice). `make lint`
**fails** on these (error tier — the whole ruleset was anchored in the Wave-2
remediation, so this is now a regression guard). A source is considered
**anchored** when, in the same `patterns:` AND-scope, one of the following
constrains the source's root metavariable:

- a `pattern-inside` handler/framework context (the express/koa idiom — see
  `rules/javascript/express/sql-injection-string-concat.yaml`), or
- a `metavariable-regex` / `metavariable-pattern` / `metavariable-type` on the
  root (e.g. pin `$ARGV` to `^argv$`, or type it to a request class), or
- an inline typed-parameter binding in the pattern itself, e.g.
  `(javax.servlet.http.HttpServletRequest $REQ)`.

`focus-metavariable` does **not** anchor — it selects the reported range, it
does not constrain the value. PHP superglobals (`$_GET[$K]` …) are literal
tokens, not metavariables, so they are never flagged.

When a source is legitimately unanchorable (zip entry names, stdin, sockets)
and no `metavariable-regex` fits, either demote the rule to
`confidence: LOW` + `severity: WARNING`, or add the escape hatch:

```yaml
metadata:
  vygl_lint_allow: [unanchored-source]
  vygl_lint_note: "CLI arg source; anchored by argc/argv main() shape only"
```

`make lint --worklist benchmark/unanchored_worklist.json` emits the full
machine-readable backlog (per-pack, tiered) that drives the source-anchoring
remediation batches.
