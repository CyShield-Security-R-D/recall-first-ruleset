#!/bin/sh
# After the v3 rescoring (first pass) and its parity gate: emit the decision-relevant CVE
# findings from the rescored runs and verify them with glm-5.3-flash, three independent runs.
R=/home/user/vygl_evaluation; cd $R; export PATH=$R/bin:$R/.venv/bin:$PATH; H=/home/user/vygl_evaluation/work/vygl-research/e2e-harness  
O=$R/out/cve-verify-v3; mkdir -p $O; L=$O/progress.log
need="heldout-A heldout-B heldout-C heldout-G dev-A dev-B dev-C dev-G"
for t in $need; do until [ -s $R/out/final-v3/$t-r1/summary.json ]; do sleep 120; done; done
echo "rescoring r1 complete $(date)" >> $L
for t in $need; do c=${t%-*}; k=${t#*-}; PARITY_V3=r1 python scripts/scorer_parity.py $c $k >> $O/parity.log 2>&1; done
if grep -q '^FAIL' $O/parity.log; then echo "PARITY FAILED: stopping before verification $(date)" >> $L; exit 1; fi
echo "parity passed $(date)" >> $L
until grep -q ALL_COMPLETE $R/out/verify-repeats.glm.log 2>/dev/null; do sleep 120; done
for t in $need; do CVE_VERIFY_V3=1 CVE_VERIFY_OUT=$O python scripts/cve_verify_v2.py emit $t >> $O/emit.log 2>&1; done
for run in 1 2 3; do
  D=$O/run$run; mkdir -p $D
  for t in $need; do
    cp $O/$t.findings.json $D/$t.findings.json
    [ -s $D/$t.verdicts.json ] || ( export VYGL_AI_DISABLE_THINKING=1 VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=glm-5.3-flash VYGL_AI_BASE_URL=https://api.z.ai/api/coding/paas/v4 VYGL_AI_API_KEY=$GLM_KEY; cd $H && python -m pipeline.run verify --in $D/$t.findings.json --out $D/$t.verdicts.json --concurrency 8 --rpm 200 ) > $D/verify.$t.log 2>&1
    CVE_VERIFY_V3=1 CVE_VERIFY_OUT=$D python $R/scripts/cve_verify_v2.py score $t >> $D/run.log 2>&1
  done
  echo "glm run $run complete $(date)" >> $L
done
echo GLM_CVE_V3_COMPLETE >> $L
