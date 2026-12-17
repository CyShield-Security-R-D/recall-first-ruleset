#!/bin/sh
# Runs 2 and 3 of the verifier for one model, on every set already verified once:
# CVE held-out and development corpora (4 rulesets each) and the production findings
# (4 rulesets). Same findings files, prompt, settings and harness as run 1; each run starts
# with an empty verdict cache (the harness caches only within a run).
#   run_verify_repeats.sh glm|qwen        (keys and endpoints from the environment)
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH; H=/home/user/vygl_evaluation/work/vygl-research/e2e-harness  
M=$1
if [ "$M" = glm ]; then C1=$R/out/cve-verify; P1=$R/out/prod; else C1=$R/out/cve-verify-qwen; P1=$R/out/prod/qwen; fi
verify() {
  if [ "$M" = glm ]; then
    ( export VYGL_AI_DISABLE_THINKING=1 VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=glm-5.3-flash VYGL_AI_BASE_URL=https://api.z.ai/api/coding/paas/v4 VYGL_AI_API_KEY=$GLM_KEY; cd $H && python -m pipeline.run verify --in $1 --out $2 --concurrency 8 --rpm 200 ) > $3 2>&1
  else
    ( export VYGL_AI_EXTRA_BODY='{"reasoning_effort":"none"}' VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=qwen3.8-27b VYGL_AI_BASE_URL=$QWEN_URL VYGL_AI_API_KEY=$QWEN_KEY; python $R/scripts/verify_wrap.py verify --in $1 --out $2 --concurrency 1 --rpm 400 ) > $3 2>&1
  fi
}
for run in 2 3; do
  C=$C1/run$run; P=$P1/run$run; mkdir -p $C $P
  for t in heldout-B heldout-A heldout-C heldout-G dev-B dev-A dev-C dev-G; do
    cp $R/out/cve-verify/$t.findings.json $C/$t.findings.json
    [ -s $C/$t.verdicts.json ] || verify $C/$t.findings.json $C/$t.verdicts.json $C/verify.$t.log
    CVE_VERIFY_OUT=$C python $R/scripts/cve_verify_v2.py score $t >> $C/run.log 2>&1
  done
  for k in vygl-B semgrep gitlab vygl-A; do
    [ -s $P/$k.verdicts.json ] || verify $R/out/prod/$k.findings.json $P/$k.verdicts.json $P/verify.$k.log
  done
  echo "RUN$run COMPLETE" >> $R/out/verify-repeats.$M.log
done
echo ALL_COMPLETE >> $R/out/verify-repeats.$M.log
