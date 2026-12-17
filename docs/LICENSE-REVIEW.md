# Licence review for an MIT release

Date: 17 Dec 2026. Scope: every tracked file of this repository on the Vygl Focus branch
(`low-noise`) and the Vygl Sense branch (`main`), compressed run records included; the
`research/` folder holds the companion research material, which the independent review covered. Question:
can the repository be released under the MIT License, and does it contain anything whose licence
or origin conflicts with that? This is an engineering review of origin and licence notices, not
legal advice; the points that need counsel are listed at the end.

**Result: yes.** Original content is released under MIT ([LICENSE](../LICENSE)), copyright
CyShield. Rules and test files taken from upstream keep their upstream licences, all MIT or
Apache-2.0, which is compatible with an MIT release; each is recorded in
[ATTRIBUTION.yaml](../ATTRIBUTION.yaml), with texts in [THIRD-PARTY-LICENSES/](../THIRD-PARTY-LICENSES)
and notices in [NOTICE](../NOTICE). `make licence-check` (in `make check` and in CI) enforces the
result.

## Findings by component

Figures are for Sense.

| Component | Origin and licence | Evidence | Action taken |
|---|---|---|---|
| Rule YAML written here (1,856) | original, MIT | 7.4% of pattern lines equal a semgrep-rules pattern line and 2.4% a line of GitLab's LGPL rules: the level expected for identical API names. Ten audit-tier variants of vendored GitLab rules reuse 38-91% of that rule's MIT message or patterns. 193 rules were written using semgrep-rules' test files as a reference; compared line by line, no rule text was copied (highest message overlap with a Semgrep message 7.8%), though 30 of them share a distinctive rule name with a Semgrep rule. | none to rule files; ATTRIBUTION and NOTICE list the ten audit variants |
| Rules taken from upstream (214) | 139 GitLab SAST (MIT), 26 gosec via GitLab (Apache-2.0), 49 0xdea (MIT) | Every GitLab-sourced rule matched by upstream id to its file in gitlab-sast-rules; each upstream header reads "MIT (c) GitLab Inc." or "Apache 2.0 (c) gosec". None comes from GitLab's `rules/lgpl*`, `rules/gitlab` (EE) or `c/` (GPL-2.0) folders. All 49 0xdea rules match upstream at the pinned commit with the author kept. Three GitLab MIT rules (javascript.xss.mustache-escape, python.exec.subprocess-popen-shell-true, python.exec.start-process-with-no-shell) carry message text identical or close to a semgrep-rules message, and two (java.password.constantdbpassword, emptydbpassword) a message identical to GitLab's LGPL-3.0 Kotlin version of the same check; the release relies on GitLab's per-file MIT grant. | the 26 Apache-2.0 files keep gosec's header and say how they were modified (Apache-2.0 §4(b), 4(c)); gosec licence text included |
| Test files taken from upstream (125) | 48 0xdea (MIT), 22 GitLab (MIT), 19 gosec via GitLab (Apache-2.0), 33 Bandit via GitLab (Apache-2.0, "(c) PyCQA"), 3 eslint-plugin-security via GitLab (Apache-2.0; GitLab's header names MIT, JS Foundation) | Token similarity to the upstream test file above 0.6, or an upstream licence header. None of them has a non-permissive upstream. | listed per source in ATTRIBUTION.yaml; headers kept; the 55 Apache-2.0 files say how they were changed; Bandit and eslint-plugin-security licence texts (and the MIT text the header names) included |
| Test files written here (1,946) | original, MIT | 297 were rewritten from the rule alone, without access to the replaced files: 252 in Nov 2026 (the 59 with LGPL-3.0 headers and the fixtures of the 193 rules) and 45 in Dec 2026, the same files as on Focus. No rewritten file exceeds 0.56 token similarity to its upstream counterpart. Across all test files 1.28% of lines occur in semgrep-rules test files and 0.67% in GitLab's non-MIT test files. Where the pre-audit Sense rule behaves differently from Focus, the test file records it as `todook:`/`todoruleid:`; two files pass a 10% threshold (`go/crypto/tlsversion.go`, `javascript/node-stdlib/ssrf-puppeteer.js`), through single API idioms such as `MinVersion: tls.VersionTLS12,`. | rewritten; every test passes `semgrep --test --strict` |
| Tooling (`vygl_rules/`, `ingest/`, `benchmark/*.py`, `tests/`) | written here, MIT | No copied-code markers. `ingest/lint.py` ports the structural rule checks of the owner's own Vygl platform. Dependencies: PyYAML, jsonschema (with attrs, referencing, rpds-py, jsonschema-specifications), pytest and the optional anthropic SDK are all MIT. The scan engines (opengrep, semgrep; LGPL-2.1) run as separate programs and are neither distributed nor linked. A wheel built from the tree declares MIT and ships LICENSE and NOTICE. | `make licence-check` rewritten and added to CI |
| Knowledge, packs, examples, probes | written here, MIT | Prose written here; external sources are cited by link. Five probe files kept one generic line from an in-house connector. | the line rewritten; knowledge records state MIT |
| CVE ground truth and evaluation records | facts written here, MIT | `sink` fields quoted a line of each upstream project's code (401 values, plus 252 in `benchmark/cve_miss_worklist.md`); the compressed run records held 272 evidence snippets of upstream code (292,186 characters, some from GPL-3.0 and AGPL-3.0 projects) and 34 engine errors quoting upstream code. The precision-audit evaluation records are on the Focus branch only. Identifiers, repository URLs, commit hashes, paths, line numbers and CWE ids are facts. | code removed: notes kept as `sink_note`, evidence keeps path, lines and sha256, errors carry a placeholder; scoring of the run records is unchanged (638 cases compared); schema rule 7 and the licence gate forbid quoting upstream code |
| Documentation | written here, MIT | CWE ids and titles appear in metadata and some messages paraphrase CWE descriptions. | MITRE CWE notice in NOTICE |
| `assets/vygl-mark.png` | the Vygl logo | A copyright licence does not grant trademark rights. | trademark line in NOTICE |
| CI (`.github/`) | written here | uses GitHub's own actions (MIT) | licence gate added |

## Internal material

The same pass looked for material that should not leave the organisation: in-house project
names, internal hosts, personal paths, e-mail addresses, private keys and tokens. In-house names
occurred only in probe comments (removed) and one in-house line in five probes (rewritten). The
engine and corpus paths of an earlier machine (`/home/<user>/...`) were made relative, in the
compressed run records too (118). The public repository starts from a single commit of this
state; the development history, which still holds the replaced test files, the removed excerpts
and paths, is not published. E-mail addresses are upstream authors' (0xdea), placeholders
(`example.com`, `*.test`) or fixture data; every key-like value is a fixture placeholder (for
example AWS's documented `AKIAIOSFODNN7EXAMPLE`); the private IP addresses are fixture values.

## Independent review

Four reviewers, each working read-only from the files and not from this document, checked the
repository on 17 Dec 2026: rules taken from upstream and their licence obligations; copying in
rules and test files; everything else in the repository; and the companion research repository.
They found no material from a non-permissive source in the rules or test files. They found that
an earlier version of this review was wrong or incomplete on six points, all now corrected:
120 upstream test files (Bandit, gosec, eslint-plugin-security, GitLab, 0xdea) were described as
written here; ten audit variants were counted as four; upstream code and personal paths remained
in the compressed run records; the 26 Apache-2.0 rule files had lost gosec's header; five probes
kept an in-house line; and the licence gate missed `.yml` files, second rules in a file, licence
metadata, compressed files and several licence names, and was not run in CI. Each of those cases
is now a test the gate fails on.

## Open points for the owner and counsel

1. **Semgrep test files as a reference.** 193 rules were written using semgrep-rules' test files
   (Semgrep Rules License v1.0, which restricts use) to check behaviour. No text was copied, but
   whether that use falls under the licence's restriction is a legal question.
2. **GitLab's grants.** The release relies on GitLab's per-file MIT headers, including for the
   rule messages that match Semgrep's or GitLab's own LGPL files, and for GitLab's Java and C#
   rules whose names descend from find-sec-bugs (LGPL).
3. **Apache-2.0 notices.** Each Apache-2.0 file keeps its upstream header and a change note, and
   NOTICE carries the copyright; counsel may confirm this meets section 4.

## How it was checked

Comparison corpora: semgrep-rules at `b26496d` (Jun 2026, reference only, not distributed),
gitlab-sast-rules at `83144bd` (Nov 2026; the pinned `d580ded` is not in the shallow clone, and
the changelog shows no licence-header changes between them), 0xdea semgrep-rules at `9a366a0`.
Lines were compared after removing whitespace, comment markers and test annotations, counting
only lines of 20 or more characters that are not imports; messages as six-word shingles; test
files by token sequence similarity to their upstream counterpart.
