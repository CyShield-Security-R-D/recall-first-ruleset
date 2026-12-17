#!/bin/sh
# Verifier (glm-5.3-flash, production prompt via e2e-harness) on the CVE benchmark:
# held-out 252 first, then the development corpus. Key from the environment.
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH; O=$R/out/cve-verify; mkdir -p $O
export VYGL_AI_DISABLE_THINKING=1 VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=glm-5.3-flash VYGL_AI_BASE_URL=https://api.z.ai/api/coding/paas/v4
for t in heldout-B heldout-A heldout-C dev-B dev-A dev-C; do
  [ -s $O/$t.findings.json ] || python $R/scripts/cve_verify_v2.py emit $t >> $O/run.log 2>&1
  [ -s $O/$t.verdicts.json ] || (cd ${VYGL_HARNESS:?set VYGL_HARNESS to the vygl-research e2e-harness directory} && python -m pipeline.run verify --in $O/$t.findings.json --out $O/$t.verdicts.json --concurrency 8 --rpm 200) > $O/verify.$t.log 2>&1
  python $R/scripts/cve_verify_v2.py score $t >> $O/run.log 2>&1
done
echo CVE_VERIFY_COMPLETE >> $O/run.log
