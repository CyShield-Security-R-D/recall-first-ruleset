# Benchmark

Per-vulnerability recall measurement of vygl-rules vs **Semgrep Community** on public benchmark
applications. These are development sets the rules were tuned against, not held-out code; the
real-CVE scorer (`score_cve.py`, `docs/eval/CVE-SCORING.md`) and the November 2026 held-out
results (`docs/eval/precision-audit-2026-11/`) are separate. **Results + methodology + caveats: [`../docs/BENCHMARKS.md`](../docs/BENCHMARKS.md).**

## Contents
- **`score.py`** — the scorer. Modes:
  - `owasp <findings.json>` — score against OWASP Benchmark's per-line ground truth
    (`vendor/benchmark/expectedresults-1.2.csv`) → precision/recall/F1/Youden per CWE category.
  - `dvwa <findings.json>` — per-variant recall/precision (low/med/high vulnerable, impossible secure).
  - `vulns <groundtruth.yaml> <findings.json>` — per-vulnerability recall against a documented-catalog
    ground truth. The published DSVW/NodeGoat numbers use this mode.
  - `coverage <vygl.json> <semgrep.json>` — raw finding-count + distinct-CWE-class diff. Exploratory
    only; **not** a recall metric (it counts vuln *types* a ruleset can express, not bugs it caught).
- **`groundtruth/`** — per-app ground truth (`dsvw.yaml`, `nodegoat.yaml`), each anchored to the
  app's own documented vulnerability catalog, reduced to SAST-detectable sinks.
- `corpora/` — gitignored working dir; corpora are fetched into `vendor/` (see below).
- **`noise.py`** — the **noise** benchmark (the opposite axis): scan the prod engine + ruleset over
  real, *mostly-benign* code and rank the loudest-firing rules by a composite noise-risk score
  (finding-volume on clean code ≈ FP proxy). Surfaces super-noisy rules to tighten before
  production. Run `make noise-fetch && make noise`. Methodology + caveats:
  [`../docs/NOISE.md`](../docs/NOISE.md).

## Run
```bash
pip install semgrep          # 1.164.0 used for the published numbers
# corpora (gitignored under vendor/)
git clone --depth 1 https://github.com/OWASP-Benchmark/BenchmarkJava vendor/benchmark
git clone --depth 1 https://github.com/stamparm/DSVW vendor/dsvw
git clone --depth 1 https://github.com/OWASP/NodeGoat vendor/nodegoat

# OWASP Benchmark (Java) — precise precision/recall
semgrep scan --json --metrics off --no-git-ignore --config rules/java \
  vendor/benchmark/src/main/java/org/owasp/benchmark/testcode > /tmp/vygl.json
semgrep scan --json --metrics off --no-git-ignore --config vendor/semgrep-rules/java \
  vendor/benchmark/src/main/java/org/owasp/benchmark/testcode > /tmp/sg.json
python benchmark/score.py owasp /tmp/vygl.json     # vygl
python benchmark/score.py owasp /tmp/sg.json       # semgrep community

# Per-vulnerability recall (DSVW / NodeGoat) — scan, then score vs documented-catalog ground truth
semgrep scan --json --metrics off --no-git-ignore --config rules/python \
  vendor/dsvw/dsvw.py > /tmp/dsvw_v.json
python benchmark/score.py vulns benchmark/groundtruth/dsvw.yaml /tmp/dsvw_v.json
# NodeGoat: scan the FULL repo — the hardcoded secrets live in config/, not app/
semgrep scan --json --metrics off --no-git-ignore \
  --config rules/javascript --config rules/typescript \
  vendor/nodegoat/app vendor/nodegoat/config vendor/nodegoat/server.js > /tmp/ng_v.json
python benchmark/score.py vulns benchmark/groundtruth/nodegoat.yaml /tmp/ng_v.json
```

Latest published per-vulnerability recall (vygl vs Semgrep CE): **NodeGoat 100/43, OWASP 95/88,
DSVW 64/36, DVWA 46/29** — see the doc.
