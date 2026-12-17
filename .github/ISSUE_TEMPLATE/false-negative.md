---
name: Missed vulnerability (false negative)
about: A rule did not report code that is vulnerable
labels: false-negative
---

**Rule id** (or the rule you expected to fire):

**Minimal code** (smallest file that shows it; no proprietary code):

```
```

**Why it is vulnerable** (which class conditions hold: attacker control, reaches the sink, ...):

**Engine and mode** (`opengrep --version`, `--taint-intrafile`?; `semgrep --version`):

**Is the flow within one file?** Rules are intra-file; cross-file flows are a known limitation.
