# Tutorial: scanning code with vygl-rules

This tutorial goes from nothing to a first scan, then through what you need in practice:
narrowing a scan, output for other tools, leaving out the broad audit rules, CI, and the exact
settings behind the published measurements. Every command was run on 17–18 December 2026
with opengrep 1.25.0 on Linux x86-64, against the demo applications in `examples/apps/`. The
outputs and timings shown come from those runs; timings will differ on other machines.

The rules are plain YAML for [opengrep](https://github.com/opengrep/opengrep). They also run on
semgrep (section 8). Nothing else is needed to scan.

## 1. Install opengrep

The measurements used opengrep **1.25.0**. On Linux x86-64:

```bash
mkdir -p ~/.local/bin
curl -fsSL -o ~/.local/bin/opengrep \
  https://github.com/opengrep/opengrep/releases/download/v1.25.0/opengrep_manylinux_x86
chmod +x ~/.local/bin/opengrep
opengrep --version        # prints 1.25.0
```

`~/.local/bin` must be on your `PATH`. The same release has binaries for other platforms; swap
the file name at the end of the URL:

| Platform | File |
|---|---|
| Linux x86-64 (glibc) | `opengrep_manylinux_x86` |
| Linux ARM64 (glibc) | `opengrep_manylinux_aarch64` |
| Linux on musl (Alpine) | `opengrep_musllinux_x86`, `opengrep_musllinux_aarch64` |
| macOS, Apple silicon | `opengrep_osx_arm64` |
| macOS, Intel | `opengrep_osx_x86` |
| Windows | `opengrep_windows_x86.exe` |

Only the Linux x86-64 binary was used for the measurements and for this tutorial.

## 2. Get the rules and pick an edition

| Edition | Branch | Rules | Use it when |
|---|---|---|---|
| **Vygl Focus**, low-noise | `low-noise` | 2,065 | findings go straight to people or to CI |
| **Vygl Sense**, high-sensitivity, 0.4.1 | `main` | 2,070 | every finding is checked afterwards, by an AI verifier or a person |

On 252 held-out CVEs, Focus detected 72 and Sense 75. On 12 of our own codebases, Focus
produced 897 findings and Sense 12,491 (README, "How it compares").

```bash
git clone --branch low-noise https://github.com/CyShield-Security-R-D/recall-first-ruleset.git vygl-focus
git clone --branch main https://github.com/CyShield-Security-R-D/recall-first-ruleset.git vygl-sense
```

Each rule is a file `rules/<language>/<library or topic>/<rule>.yaml`, next to a test file that
shows what it matches and what it must not match. The rest of this tutorial uses Focus. Every
command works the same on Sense; the differences are in section 8.

## 3. First scan

The repository includes three small, deliberately vulnerable applications. Scan the Flask one:

```bash
cd vygl-focus
opengrep scan --taint-intrafile --config rules/ examples/apps/flask-shop
```

Each finding is printed with its rule, message and code line. The run ends with:

```
Ran 358 rules on 2 files: 33 findings.
```

opengrep loaded all 2,065 rules and ran the 358 that apply to Python. Among the findings are
SQL injection at six queries in `app.py` and a path traversal at line 95. Most of the run time
(about 90 seconds here) goes to loading the rules, not to scanning; section 4 shows how to
load fewer.

Two things to know:

- **`--taint-intrafile`** lets taint rules follow data from one function to another in the same
  file. Without it they only follow data within a single function. Every measurement used it.
- **Only files git tracks are scanned** when the target is inside a git repository; opengrep says
  "Scan was limited to files tracked by git". Add `--no-git-ignore` to scan untracked and
  ignored files as well.

## 4. Narrow the scan

`--config` takes a language folder, several folders, or a single rule file:

```bash
# one language: 19 s instead of 90 s, the same 33 findings
opengrep scan --taint-intrafile --config rules/python/ examples/apps/flask-shop

# two languages
opengrep scan --taint-intrafile --config rules/python/ --config rules/javascript/ examples/apps

# one rule: 3 s, 6 findings
opengrep scan --taint-intrafile --config rules/python/flask/sql-injection.yaml examples/apps/flask-shop
```

opengrep runs JavaScript rules on TypeScript files too, and most rules that apply to TypeScript
code live in `rules/javascript/`. For a TypeScript project, give both `rules/javascript/` and
`rules/typescript/`, or the whole `rules/` folder.

`--exclude` skips files and folders by name or glob, and can be repeated:

```bash
opengrep scan --taint-intrafile --config rules/javascript/ --exclude node-api examples/apps
opengrep scan --taint-intrafile --config rules/ --exclude '*.min.js' --exclude vendor path/to/code
```

Very large generated or bundled files, such as minified JavaScript, can make a scan slow;
excluding them is the usual fix.

## 5. Output for other tools

**JSON**, here listed with [jq](https://jqlang.org):

```bash
opengrep scan --taint-intrafile --json --config rules/ examples/apps/flask-shop > findings.json
jq -r '.results[] | "\(.extra.severity)\t\(.check_id | sub("^.*?(?=vygl\\.)"; ""))\t\(.path):\(.start.line)"' findings.json
```

```
ERROR   vygl.python.flask.send-file-path-traversal   examples/apps/flask-shop/app.py:95
ERROR   vygl.python.flask.sql-injection              examples/apps/flask-shop/app.py:19
ERROR   vygl.python.flask.sql-injection              examples/apps/flask-shop/app.py:36
...
```

opengrep puts the folder a rule was loaded from in front of its id
(`rules.python.flask.vygl.python.flask.sql-injection`); the `sub(...)` above strips it back to
the rule's own id.

**SARIF**, for GitHub code scanning and most security dashboards, written next to the normal
output:

```bash
opengrep scan --taint-intrafile --config rules/ --sarif-output=findings.sarif examples/apps/flask-shop
```

Both files held the same 33 findings.

## 6. Leave out the audit rules

Rules whose id ends in `-audit` (230 in Focus, 237 in Sense) are broad variants of a main rule.
They have the same sinks, but treat any function parameter as untrusted input, where the main
rule needs data that comes from a request handler. All but one are marked `confidence: LOW`.
They find more and are wrong more often, so they suit a setup where every finding is checked.

Each one is in its own file named `*-audit.yaml`, so a copy of the rules without them takes two
commands:

```bash
cp -r rules rules-no-audit
find rules-no-audit -name '*-audit.yaml' -delete      # Focus: 2,065 rule files -> 1,835
opengrep scan --taint-intrafile --config rules-no-audit/ path/to/code
```

On the Flask demo the audit rules add nothing: 33 findings either way.

## 7. Run it in CI

A GitHub Actions workflow that scans every push and pull request with Focus and sends the
results to GitHub code scanning:

```yaml
name: vygl-rules
on: [push, pull_request]

jobs:
  sast:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      security-events: write
    steps:
      - uses: actions/checkout@v4
      - name: Install opengrep 1.25.0
        run: |
          mkdir -p "$HOME/.local/bin"
          curl -fsSL -o "$HOME/.local/bin/opengrep" \
            https://github.com/opengrep/opengrep/releases/download/v1.25.0/opengrep_manylinux_x86
          chmod +x "$HOME/.local/bin/opengrep"
          echo "$HOME/.local/bin" >> "$GITHUB_PATH"
      - name: Get vygl-rules (Vygl Focus)
        run: git clone --depth 1 --branch low-noise https://github.com/CyShield-Security-R-D/recall-first-ruleset.git "$RUNNER_TEMP/vygl-rules"
      - name: Scan
        run: opengrep scan --taint-intrafile --config "$RUNNER_TEMP/vygl-rules/rules/" --sarif-output=vygl.sarif .
      - name: Upload to code scanning
        if: always()
        uses: github/codeql-action/upload-sarif@v3
        with:
          sarif_file: vygl.sarif
```

- The rules are cloned outside the checkout, so they are not scanned themselves.
- For repeatable results, pin the rules to a commit: clone without `--depth 1`, then
  `git -C "$RUNNER_TEMP/vygl-rules" checkout <commit>`.
- opengrep exits 0 when the scan completes, with or without findings. Add `--error` to the scan
  to fail the job when there are findings (exit 1); the upload step still runs.
- SARIF upload needs GitHub code scanning, which public repositories have and private ones get
  with GitHub Advanced Security.
- Use Focus in CI. With Sense, opengrep exits 2 on every run (section 8), which fails the job.
- The commands in this workflow are the ones tested above. The workflow file itself was checked
  as YAML, not run on GitHub.

## 8. Engine notes

- **Vygl Sense on opengrep 1.25.0.** 29 of its rules (19 Java, 10 Kotlin) do not parse on this
  opengrep version. opengrep prints a "Rule parse error" for each, skips them, runs the other
  2,041 and reports their findings as usual, but exits with code 2, with or without
  `--no-strict`. Sense's measurements on opengrep ran without these 29 rules; on the `main`
  branch they are listed in `ingest/known-unloadable-opengrep.txt`. Focus carries repaired
  versions and loads all 2,065.
- **semgrep.** The rules also run on semgrep: `semgrep scan --config rules/ path/to/code`. It has
  no `--taint-intrafile` option, and results differ: with the Python rules on the Flask demo,
  semgrep 1.173.0 reported 37 findings where opengrep reported 33. The measurements used
  opengrep. The README says which rules fail on which semgrep version.
- **Exit codes (opengrep).** 0: the scan completed, with or without findings. 1: `--error` was
  given and there is at least one finding. 2: something went wrong, such as a rule that does not
  load.

## 9. The settings behind the measurements

The measurements ran opengrep through `benchmark/score_cve.py`, which passes these options:

```bash
opengrep scan --json --no-strict --x-ignore-semgrepignore-files --no-git-ignore \
  --timeout 30 --max-target-bytes 1000000 --dataflow-traces --taint-intrafile \
  --config rules/ path/to/code
```

On the three demo applications this gives 76 findings with Focus and no errors. A clean-checkout
reproduction of the benchmarks is in [REPRODUCE.md](REPRODUCE.md).

To scan the low-noise edition exactly as the preprint evaluated it (`14fd961`), apply this patch
on the `low-noise` branch. It restores the earlier form of the two Node.js
`child-process-command-injection` rules:

```bash
git apply docs/eval/precision-audit-2026-11/low-noise-as-evaluated-14fd961.patch
```

## 10. Beyond scanning: the vygl-rules tool

The repository also holds a small Python tool that uses the rules' structured knowledge: which
reviewed rules apply to a project, the evidence for a finding, repair checks, SARIF and report
output. It needs no model provider. Install it into a virtual environment from the repository
root:

```bash
python3 -m venv .venv
.venv/bin/pip install -e .
.venv/bin/vygl-rules discover examples/apps/flask-shop --pack reviewed
```

```json
{
 "schema": "vygl.discovery/1",
 "root": ".../examples/apps/flask-shop",
 "languages": {
  "python": 2
 },
 "manifests": [
  "requirements.txt"
 ],
 "rules": [
  {
   "rule": "vygl.python.flask.sql-injection",
   "status": "reviewed",
   "applies": true,
   ...
```

Its commands and the three ways to use it (a scanner with AI assistance, rules used by an AI
agent, AI verification) are in [USAGE.md](USAGE.md).
