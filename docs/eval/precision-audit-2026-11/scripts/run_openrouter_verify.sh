#!/bin/bash
# Three verifier runs per model through OpenRouter, on the same alerts as the glm-5.3-flash
# three-run comparison (out/cve-verify/<tag>.findings.json of 22 Nov and out/prod/<k>.findings.json):
# CVE held-out and development corpora (4 rulesets each), then production (4 rulesets).
# Same production prompt, system prompt, temperature (0.1) and response_format as every other
# run; the request body gains only two fields, through verify_wrap.py:
#   reasoning: {enabled: false}  -- thinking off, as for glm-5.3-flash and qwen3.8-27b
#   provider:  {order: [<one upstream>], allow_fallbacks: false, require_parameters: true}
#              -- every call of every run is served by the same upstream deployment, so
#                 run-to-run differences are the model's, not OpenRouter's routing
# Each call's upstream, model and token usage go to <dir>/usage.<set>.jsonl (verify_wrap.py).
# The three runs of one model run side by side (each run is its own process with its own
# in-run cache, exactly as in the sequential GLM runs); the models run one after the other.
#   OR_KEY=... run_openrouter_verify.sh          (key from the environment only; never on disk)
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH; cd $R
LOG=$R/out/verify-openrouter.log
MODELS="qwen4 qwen/qwen4-35b-a3b alibaba
dsv41flash deepseek/deepseek-v4.1-flash-1017 deepinfra/fp8"
[ -n "$OR_KEY" ] || { echo "OR_KEY not set" >> $LOG; exit 1; }
# ONLY=<tag> restricts the run to one model; sets that already have a verdict file are skipped,
# so this resumes a model whose run stopped part-way (see the log for why it stopped).
[ -n "$ONLY" ] && MODELS=$(grep "^$ONLY " <<< "$MODELS")

verify() {  # model upstream in out usage log
  ( export VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=$1 VYGL_AI_BASE_URL=https://openrouter.ai/api/v1 \
      VYGL_AI_API_KEY=$OR_KEY VYGL_USAGE_LOG=$5 \
      VYGL_AI_EXTRA_BODY="{\"reasoning\":{\"enabled\":false},\"provider\":{\"order\":[\"$2\"],\"allow_fallbacks\":false,\"require_parameters\":true}}"
    unset VYGL_AI_DISABLE_THINKING
    python $R/scripts/verify_wrap.py verify --in $3 --out $4 --concurrency 8 --rpm 400 ) > $6 2>&1
}

one_run() {  # tag model upstream run
  C=$R/out/cve-verify-$1; P=$R/out/prod/$1
  [ $4 = 1 ] || { C=$C/run$4; P=$P/run$4; }
  mkdir -p $C $P
  for t in heldout-B heldout-A heldout-C heldout-G dev-B dev-A dev-C dev-G; do
    cp $R/out/cve-verify/$t.findings.json $C/$t.findings.json
    [ -s $C/$t.verdicts.json ] || verify $2 $3 $C/$t.findings.json $C/$t.verdicts.json $C/usage.$t.jsonl $C/verify.$t.log
    CVE_VERIFY_OUT=$C python $R/scripts/cve_verify_v2.py score $t >> $C/run.log 2>&1
  done
  echo "$1 run$4 CVE done $(date)" >> $LOG
  for k in vygl-B semgrep gitlab vygl-A; do
    [ -s $P/$k.verdicts.json ] || verify $2 $3 $R/out/prod/$k.findings.json $P/$k.verdicts.json $P/usage.$k.jsonl $P/verify.$k.log
  done
  echo "$1 run$4 COMPLETE $(date)" >> $LOG
}

while read -r tag model upstream; do
  echo "$tag ($model via $upstream) start $(date)" >> $LOG
  for run in 1 2 3; do one_run $tag $model $upstream $run & done
  wait
  echo "$tag ALL_RUNS_COMPLETE $(date)" >> $LOG
done <<< "$MODELS"
echo OPENROUTER_VERIFY_COMPLETE >> $LOG
