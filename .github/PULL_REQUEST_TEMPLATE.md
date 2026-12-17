## What changes

<!-- rule logic / rule metadata / knowledge (class or spec) / tooling / evaluation / docs -->

## Evidence

- [ ] Regression test first: the `ruleid:`/`ok:` (or `todo*` + limitation) lines that failed before this change: <!-- file:line -->
- [ ] `vygl-rules pack test --rule <id>` passes on opengrep and semgrep (pack rules)
- [ ] Detection changes measured: `benchmark/rule_parity.py ... --out docs/evidence/<name>.json`, or `--require-identical` for descriptive-only changes
- [ ] Spec `revision` and `review` entry updated (pack rules); the reviewer kind is stated honestly (author-self is not independent review)
- [ ] `make check` passes (regenerated `manifest.json`, `pack.lock.json`, `validation.json`, `docs/`)

## What this does not show

<!-- e.g. "fixture passes" is not soundness; "the alert disappeared" is not a correct repair;
     a development-corpus change is not a held-out result -->
