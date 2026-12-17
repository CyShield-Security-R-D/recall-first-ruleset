#!/bin/sh
# After the production scans: verify every finding of each ruleset with the Vygl
# verifier (e2e-harness, production prompt), model glm-5.3-flash. Key from the environment.
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH; O=$R/out/prod
until grep -q COMPLETE $O/semgrep.log 2>/dev/null; do sleep 60; done
export VYGL_AI_DISABLE_THINKING=1 VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=glm-5.3-flash VYGL_AI_BASE_URL=https://api.z.ai/api/coding/paas/v4
for k in vygl-B semgrep vygl-A; do
  python $R/scripts/prod_emit_findings.py $k >> $O/verify.log 2>&1
  [ -s $O/$k.verdicts.json ] && continue
  (cd ${VYGL_HARNESS:?set VYGL_HARNESS to the vygl-research e2e-harness directory} && python -m pipeline.run verify --in $O/$k.findings.json --out $O/$k.verdicts.json --concurrency 8 --rpm 200) > $O/verify.$k.log 2>&1
  echo "$k verified" >> $O/verify.log
done
echo VERIFY_COMPLETE >> $O/verify.log
