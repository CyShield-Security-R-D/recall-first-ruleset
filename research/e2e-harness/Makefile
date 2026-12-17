# vygl-research — reproduce the vygl-rules §5 (rules + LLM verifier) benchmark.
PYTHON ?= python3
ENGINE ?= $(shell command -v opengrep 2>/dev/null || command -v semgrep 2>/dev/null)
VIGIL  ?= $(HOME)/vigil

# Pinned inputs (see `make fetch`).
RULES  ?= vendor/vygl-rules/rules/java
SRC    ?= vendor/benchmark/src/main/java/org/owasp/benchmark/testcode
GT     ?= vendor/benchmark/expectedresults-1.2.csv
OUT    ?= out

# NOTE on the corpus path: opengrep consults ancestor .gitignore files. If the
# corpus sits under another repo whose .gitignore excludes it (e.g. a `vendor/`
# rule), opengrep silently scans 0 files. `make fetch` therefore git-clones the
# benchmark as its OWN repo under vendor/ (its .gitignore doesn't exclude .java),
# which avoids the trap. If you point SRC at a corpus nested in a gitignored
# path, copy it to a clean dir first.

.PHONY: help sync verify-fidelity fetch scan verify score benchmark test lint clean

help:
	@echo "make sync            re-vendor prompt/parse/dataflow from \$$VIGIL (=$(VIGIL))"
	@echo "make verify-fidelity assert byte-identity to live Vigil (the 100% gate)"
	@echo "make fetch           pin the vygl-rules bundle + clone the OWASP Benchmark"
	@echo "make scan            opengrep --taint-intrafile over the corpus -> \$$OUT/findings.json"
	@echo "make verify          LLM-verify findings (needs VYGL_AI_* env) -> \$$OUT/verdicts.json"
	@echo "make score           score \$$OUT/verdicts.json (per-testcase + per-finding)"
	@echo "make benchmark       scan + verify + score, end to end"

fetch:
	@mkdir -p vendor
	@# Pin the vygl-rules bundle (rules + manifest content hash).
	@test -d vendor/vygl-rules/rules || { \
	  mkdir -p vendor/vygl-rules && cp -r $(HOME)/vygl-rules/rules vendor/vygl-rules/rules && \
	  cp $(HOME)/vygl-rules/manifest.json vendor/vygl-rules/manifest.json; }
	@# Clone the OWASP Benchmark as its OWN git repo (see corpus note above).
	@test -d vendor/benchmark || git clone --depth 1 \
	  https://github.com/OWASP-Benchmark/BenchmarkJava vendor/benchmark
	@echo "pinned rules: $$($(PYTHON) -c "import json;print(json.load(open('vendor/vygl-rules/manifest.json'))['version'])")"

sync:
	$(PYTHON) scripts/sync_from_vigil.py --vigil $(VIGIL)

verify-fidelity:
	VIGIL_PATH=$(VIGIL) $(PYTHON) -m pytest tests/test_fidelity.py -v

test:
	$(PYTHON) -m pytest -q

scan:
	@mkdir -p $(OUT)
	$(PYTHON) -m pipeline.run scan --engine $(ENGINE) --rules $(RULES) --src $(SRC) --out $(OUT)/findings.json

verify:
	$(PYTHON) -m pipeline.run verify --in $(OUT)/findings.json --out $(OUT)/verdicts.json

score:
	$(PYTHON) -m pipeline.score_e2e $(OUT)/verdicts.json --gt $(GT)

benchmark:
	@mkdir -p $(OUT)
	$(PYTHON) -m pipeline.run all --engine $(ENGINE) --rules $(RULES) --src $(SRC) --out $(OUT)/verdicts.json
	$(PYTHON) -m pipeline.score_e2e $(OUT)/verdicts.json --gt $(GT)

lint:
	ruff check . || true

clean:
	rm -rf $(OUT) .pytest_cache __pycache__ */__pycache__
