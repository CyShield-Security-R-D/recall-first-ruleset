# Research material

Write-ups and the verifier harness behind the preprint *Separating Recall from Precision in Static Application Security Testing: An Evaluation of Recall-First Rules with Language Model Verification*; the
[replication-package table](../README.md#-replication-package) maps each part of the preprint
to a path. They were written during the study and use its development names: `vygl-rules` is
the recall-first ruleset, **Vygl Sense** the high-sensitivity edition (branch `main`) and
**Vygl Focus** the low-noise edition (branch `low-noise`). Commit hashes refer to the
development history, which is not published.

| File | What it holds |
|---|---|
| [HELDOUT-VALIDATION.md](HELDOUT-VALIDATION.md) | The production study (preprint §V-C1, §V-E): both rulesets on 11 in-house repositories with adjudicated ground truth, and the failure-mode taxonomy (§V-G). Called "held-out" because the repositories had not been used for rule work at the time; they were used afterwards. |
| [RECALL-LOOP.md](RECALL-LOOP.md) | The advisory dataset (401 entries, 319 eligible) and the measurements against maintainers' fixing commits, including the verifier on fixing commits (§V-C2, §V-F3). |
| [PRECISION-AUDIT.md](PRECISION-AUDIT.md) | The precision audit, the pre-registered held-out sample of 252 vulnerabilities, the scorer corrections and parity check, and the verifier re-measured with several models, three runs each (§V-C3, §V-F7, §V-G2). Data and scripts are in [../docs/eval/precision-audit-2026-11/](../docs/eval/precision-audit-2026-11/). |
| [e2e-harness/](e2e-harness/) | The offline reproduction harness (§IV, §IX): the platform verifier's prompt, parsing and provider code vendored byte for byte with a fidelity test, and scan, verify and score steps. See its [README](e2e-harness/README.md) and [RESULTS](e2e-harness/RESULTS.md). |
| [artifacts/six-configurations.html](artifacts/six-configurations.html) | Report comparing the ruleset with semgrep-rules and GitLab SAST, each alone and with Checkov, on the production study and the advisory datasets. |
| [artifacts/benchmark-brief.body.html](artifacts/benchmark-brief.body.html) | A short brief of the same comparison. |

## In-house code

The in-house repositories are labelled Repo A to Repo K, in an order unrelated to their names.
File names, paths and line numbers inside them are withheld, and their weaknesses are reported
as totals per weakness class only.

## Licence

MIT ([LICENSE](../LICENSE)), copyright CyShield, including the platform code that
`e2e-harness/` vendors, which its owner releases under MIT. Third-party material keeps its
owners' terms:

- CVE and advisory facts (identifiers, affected packages, fix commits) come from
  [OSV](https://osv.dev) and the [GitHub Advisory Database](https://github.com/advisories)
  (CC-BY-4.0).
- CWE identifiers and names are MITRE's, used under the
  [CWE terms of use](https://cwe.mitre.org/about/termsofuse.html).
- Evaluation records refer to upstream projects by repository, commit, file path and line
  number, and do not copy their code. The exception is
  [`e2e-harness/VERIFIER-FAILURES.json`](e2e-harness/VERIFIER-FAILURES.json): it keeps the
  verifier models' written explanations, which name upstream identifiers and quote short
  expressions (a call, a format string) from the code they judged.
