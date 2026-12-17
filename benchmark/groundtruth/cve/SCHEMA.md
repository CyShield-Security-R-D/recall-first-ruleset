# Real-CVE corpus — schema and method

Organic real code, real vulnerabilities, ground truth taken from the project's own fixing
commit. This is the loop's primary scoring corpus. OWASP Benchmark and Juliet are **synthetic**
test suites whose shapes are constructed; they are kept only as regression guards, never as
optimisation targets.

## Why pre-fix / post-fix pairs

Every entry pins two commits of the same real repository:

* `vuln_commit` — the parent of the fix. The code here **is** vulnerable at the annotated lines.
* `fix_commit` — the maintainers' fix.

That yields two independent measurements from one entry:

* **recall** — does the scanner flag the annotated line at `vuln_commit`?
* **specificity** — is it quiet at `fix_commit`? A rule that fires on both is matching the
  *shape* of the code, not the defect, and its recall credit is not real.

A tool that reports the line before and after the fix gets **no credit**. This is the property
a synthetic benchmark cannot test, and it is the main reason to prefer this corpus.

## Entry format

```yaml
corpus: cve-python
generated: 2026-09-16
entries:
  - id: CVE-2024-12345
    repo: https://github.com/org/project
    vuln_commit: <40-hex sha>      # parent of the fix; code is vulnerable here
    fix_commit: <40-hex sha>       # the maintainers' fix
    cwe: 89                        # integer, primary CWE
    class: sql-injection           # short slug matching the defect family
    severity: high
    files:
      - path: pkg/module/handler.py   # path AS IT EXISTS AT vuln_commit
        lines: [123]                  # vulnerable line(s) at vuln_commit
    sink_note: "user_id from the request is formatted into the SQL text"   # optional; own words only
    sast_detectable: true
    reason_if_not: ""              # required when sast_detectable is false
    fix_summary: "parameterised the query"
    source: "https://github.com/org/project/commit/<sha>"
```

## Inclusion rules

1. **The vulnerable line must be verifiable in the fix diff.** Read the diff. A CVE description
   is not evidence; the line the maintainer changed is.
2. **`path` and `lines` are as they exist at `vuln_commit`**, not at HEAD and not at the fix.
3. **Mark `sast_detectable: false` honestly** — and still include the entry. Access control,
   business logic, missing rate limiting, race conditions, dependency-only issues and
   cryptographic protocol flaws are not pattern/intrafile-taint detectable. They are excluded
   from the scored denominator but recorded so the corpus documents its own scope.
4. **Prefer defect classes the ruleset claims to cover** — injection, XSS, SSRF, path traversal,
   deserialization, command injection, XXE, prototype pollution, hardcoded secrets, weak crypto.
5. **No synthetic or example code.** Real projects with real users only.
6. One entry per CVE. If a CVE fixes several distinct sinks, list them all under `files`.
7. **Never quote the upstream project's code.** `path` and `lines` locate the sink; `sink_note`
   describes it in the corpus author's own words. Upstream projects carry their own licences
   (many copyleft), and this repository is meant for release under MIT. An earlier `sink` field held a
   copied line of code; it was removed on 17 Dec 2026 and only the authors' notes were kept.
