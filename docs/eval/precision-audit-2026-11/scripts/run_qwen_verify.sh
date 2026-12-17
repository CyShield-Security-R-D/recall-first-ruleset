#!/bin/sh
# Second verifier model: qwen3.8-27b (NVFP4 quantisation by Unsloth, self-hosted,
# OpenAI-compatible endpoint from ~/.pi/agent/models.json; reasoning switched off with
# reasoning_effort=none, the server otherwise returns no answer). Same production prompt and harness as the glm-5.3-flash runs, same findings
# files. Endpoint and key come from the environment.
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH
G=$R/out/cve-verify; Q=$R/out/cve-verify-qwen; P=$R/out/prod; mkdir -p $Q $P/qwen
export VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=qwen3.8-27b CVE_VERIFY_OUT=$Q
unset VYGL_AI_DISABLE_THINKING; export VYGL_AI_EXTRA_BODY='{"reasoning_effort":"none"}'
H=${VYGL_HARNESS:?set VYGL_HARNESS to the vygl-research e2e-harness directory}
for t in heldout-B heldout-A heldout-C dev-B dev-A dev-C; do
  until [ -s $G/$t.findings.json ]; do sleep 60; done
  cp $G/$t.findings.json $Q/$t.findings.json
  [ -s $Q/$t.verdicts.json ] || (python $R/scripts/verify_wrap.py verify --in $Q/$t.findings.json --out $Q/$t.verdicts.json --concurrency 4 --rpm 400) > $Q/verify.$t.log 2>&1
  python $R/scripts/cve_verify_v2.py score $t >> $Q/run.log 2>&1
done
echo CVE_VERIFY_COMPLETE >> $Q/run.log
for k in vygl-B semgrep vygl-A; do
  until [ -s $P/$k.findings.json ] && grep -q "$k verified" $P/verify.log 2>/dev/null; do sleep 120; done
  [ -s $P/qwen/$k.verdicts.json ] || (python $R/scripts/verify_wrap.py verify --in $P/$k.findings.json --out $P/qwen/$k.verdicts.json --concurrency 4 --rpm 400) > $P/qwen/verify.$k.log 2>&1
  echo "$k verified" >> $P/qwen/verify.log
done
echo VERIFY_COMPLETE >> $P/qwen/verify.log
