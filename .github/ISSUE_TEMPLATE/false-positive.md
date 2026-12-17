---
name: Wrong report (false positive)
about: A rule reported code that is not vulnerable
labels: false-positive
---

**Rule id and finding** (`path:line`, from `vygl-rules scan` or engine JSON):

**Minimal code**:

```
```

**Why it is safe** — name the mitigation. Some mitigations are not effective whatever the
comments say (manual escaping, scheme-only URL checks); see `knowledge/classes/`:

**Engine and mode**:
