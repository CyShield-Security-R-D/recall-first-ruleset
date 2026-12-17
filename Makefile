# vygl-rules developer + CI tasks.
#
# SEMGREP is the rule-test engine for `make test`. Use semgrep first: it is the
# reference engine the rules are authored + benchmarked against (BENCHMARKS.md
# pins semgrep 1.165), and `--test`'s strict per-annotation contract asserts rule
# LOGIC, not cross-engine identical output. Prod compatibility (does opengrep
# load + run every rule without crashing) is a separate signal — see `make
# parity`, which uses opengrep. The two engines' taint analyses legitimately
# differ on a few rules (e.g. opengrep under-tracks taint through an intermediate
# variable into an `x[k]=v` index-assignment sink), so gating `--test` on opengrep
# would fail on engine limitations rather than rule defects. Override: make test SEMGREP=opengrep
SEMGREP ?= $(shell command -v semgrep 2>/dev/null || command -v opengrep 2>/dev/null)
PYTHON  ?= python3
RULES   ?= rules

# Engine that can read the repo mount for benchmark/gap scans (the snap semgrep
# cannot; the pip build can). Defaults to whatever semgrep/opengrep is on PATH;
# override for a specific build: make gap GAP_SEMGREP=/path/to/semgrep
GAP_SEMGREP ?= $(shell command -v semgrep 2>/dev/null || command -v opengrep 2>/dev/null)

.PHONY: check lint licence-check test notice notice-check version version-check parity stats gap recall recall-delta audit-tier noise noise-fetch help \
        tooling-test knowledge-check pack-lock pack-check pack-test docs docs-check eval-demo

help:
	@echo "make lint          structural + metadata + naming + fixture-pairing checks"
	@echo "make test          $(notdir $(SEMGREP)) --test (strict) over every rule"
	@echo "make parity        prod engine (opengrep --taint-intrafile) must load every rule not listed as known-unloadable"
	@echo "make notice        regenerate NOTICE from ATTRIBUTION.yaml"
	@echo "make notice-check   fail if NOTICE is stale (CI)"
	@echo "make licence-check  fail on non-MIT-compatible licence notices or a missing MIT LICENSE (CI)"
	@echo "make version       regenerate manifest.json (content-addressed bundle version)"
	@echo "make version-check  fail if manifest.json is stale (CI)"
	@echo "make stats         regenerate STATS.md coverage report"
	@echo "make gap           measure vygl coverage gaps vs semgrep-rules (oracle FIXTURES)"
	@echo "make recall        measure recall gaps vs semgrep-rules on ORGANIC real code"
	@echo "make recall-delta  diff the two most recent recall snapshots (loop iteration)"
	@echo "make audit-tier    list anchored taint rules eligible for a parameter-source companion"
	@echo "make noise-fetch   clone the mostly-benign noise corpora into vendor/noise/"
	@echo "make noise         rank super-noisy rules over benign real code -> benchmark/noise_report.*"
	@echo "make tooling-test  pytest over the vygl_rules package (engine tests skip without an engine)"
	@echo "make knowledge-check  knowledge/spec contracts and cross-references"
	@echo "make pack-check    pack lock fresh + every 'reviewed' label backed by a validation record"
	@echo "make pack-test     rerun the reviewed pack's semantic tests + repair examples (both engines)"
	@echo "make docs-check    fail if generated docs/pack and docs/knowledge are stale"
	@echo "make eval-demo     investigation-evaluation plumbing demo (authored responses, no model)"
	@echo "make check         lint + notice/version/knowledge/pack/docs checks + tooling tests + rule tests (CI)"

check: lint licence-check notice-check version-check knowledge-check pack-check docs-check tooling-test test

lint:
	$(PYTHON) ingest/lint.py $(RULES)

# Strict test: every rule run against its paired fixture; ruleid/ok annotations
# must match exactly. Strict surfaces malformed rules that prod's --no-strict hides.
test:
	@test -n "$(SEMGREP)" || { echo "error: neither opengrep nor semgrep on PATH"; exit 1; }
	$(SEMGREP) --test --strict --config $(RULES) $(RULES)

# Production-engine parity gate (ingest/parity.py): runs the engine exactly as
# production does (opengrep --taint-intrafile --no-strict) and fails if any rule it
# cannot load is not already recorded in ingest/known-unloadable-<engine>.txt. The
# previous target only checked the exit status, which stays 0 while --no-strict
# silently drops unparsable rules. Prefer opengrep for a true prod-parity check.
PARITY_ENGINE ?= $(shell command -v opengrep 2>/dev/null || command -v semgrep 2>/dev/null)
parity:
	@test -n "$(PARITY_ENGINE)" || { echo "error: no engine on PATH"; exit 1; }
	$(PYTHON) ingest/parity.py --engine $(PARITY_ENGINE)

notice:
	$(PYTHON) ingest/gen_notice.py

# ---------------------------------------------------------------- tooling + reviewed pack
tooling-test:
	$(PYTHON) -m pytest -q tests

knowledge-check:
	$(PYTHON) -m vygl_rules knowledge check

pack-lock:
	$(PYTHON) -m vygl_rules pack lock

# Lock freshness is checked first: a stale lock means pack content changed without
# the identity (and therefore the validation record) being regenerated.
pack-check:
	$(PYTHON) -m vygl_rules pack lock --check
	$(PYTHON) -m vygl_rules pack check

pack-test:
	$(PYTHON) -m vygl_rules pack test

docs:
	$(PYTHON) -m vygl_rules docs

docs-check:
	$(PYTHON) -m vygl_rules docs --check

EVAL_OUT ?= out/eval-demo
eval-demo:
	$(PYTHON) benchmark/eval_investigation.py run --config benchmark/eval/configs/demo-authored.yaml --out $(EVAL_OUT)
	@echo "report: $(EVAL_OUT)/report.md"

licence-check:
	$(PYTHON) ingest/licence_check.py

notice-check:
	$(PYTHON) ingest/gen_notice.py --check

# manifest.json carries the content-addressed bundle version (<semver>+<hash>).
# The hash is derived from the rule YAMLs, so `version-check` fails CI whenever
# rules change without manifest.json being regenerated — the version can never
# silently drift from the shipped ruleset.
version:
	$(PYTHON) ingest/gen_version.py

version-check:
	$(PYTHON) ingest/gen_version.py --check

stats:
	$(PYTHON) ingest/stats.py --print

# Coverage-gap report: run vygl rules over semgrep-rules' own security fixtures
# (used only as an oracle) + static sink cross-reference -> benchmark/semgrep_gap_report.*
# The report lists Semgrep's rule paths, so it is never committed (see .gitignore).
gap:
	VYGL_SEMGREP=$(GAP_SEMGREP) $(PYTHON) benchmark/semgrep_gap.py

# Noise report: scan the prod engine + ruleset over real, mostly-benign open-source
# code (vendor/noise/) and rank the loudest-firing rules by a composite noise-risk
# score -> benchmark/noise_report.*. Volume on benign code is an FP proxy (see
# docs/NOISE.md). Informational, NOT in `check` (needs network clones + long scans).
# Uses the same engine as `parity` ($(SEMGREP), opengrep-first) with --taint-intrafile.
noise-fetch:
	$(PYTHON) benchmark/noise.py --print-fetch | sh

noise:
	VYGL_NOISE_SEMGREP=$(SEMGREP) $(PYTHON) benchmark/noise.py

# ---------------------------------------------------------------- recall loop
# `gap` diffs the two rulesets over the ORACLE'S OWN FIXTURES: exhaustive, but
# written by the oracle's authors in the oracle's world. `recall` is the organic
# counterpart -- both rulesets over ~1.1 GB of real application code, where a
# finding the oracle reports and vygl does not is a capability gap on the kind of
# code customers actually scan. Each ruleset runs on ITS OWN production engine
# (vygl on opengrep, semgrep-rules on semgrep); scoring a ruleset on a foreign
# engine measures engine compatibility, not rule recall.
RECALL_FLAGS ?= --jobs 12
recall:
	$(PYTHON) benchmark/recall_gap.py $(RECALL_FLAGS)

# Rules changed but the oracle did not -- rescan only our side (roughly half the time).
recall-vygl:
	$(PYTHON) benchmark/recall_gap.py --refresh-vygl $(RECALL_FLAGS)

recall-delta:
	$(PYTHON) benchmark/recall_gap.py --compare

# Audit-tier companions for context-anchored taint rules (see ingest/gen_audit_tier.py).
audit-tier:
	$(PYTHON) ingest/gen_audit_tier.py --list
