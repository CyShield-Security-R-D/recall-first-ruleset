#!/bin/sh
# Verifier on the GitLab-rules findings, both models, same pipeline as the other rulesets.
# Expects GLM_KEY, QWEN_URL, QWEN_KEY in the environment.
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH
G=$R/out/cve-verify; Q=$R/out/cve-verify-qwen; P=$R/out/prod; H=${VYGL_HARNESS:?set VYGL_HARNESS to the vygl-research e2e-harness directory}
until grep -q GITLAB_COMPLETE $R/out/gitlab/done.log 2>/dev/null; do sleep 60; done
python $R/scripts/prod_emit_findings.py gitlab >> $P/verify.log 2>&1
glm() { ( export VYGL_AI_DISABLE_THINKING=1 VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=glm-5.3-flash VYGL_AI_BASE_URL=https://api.z.ai/api/coding/paas/v4 VYGL_AI_API_KEY=$GLM_KEY; cd $H && python -m pipeline.run verify --in $1 --out $2 --concurrency 8 --rpm 200 ) > $3 2>&1; }
qwen() { ( export VYGL_AI_EXTRA_BODY='{"reasoning_effort":"none"}' VYGL_AI_PROVIDER=openai_compatible VYGL_AI_MODEL=qwen3.8-27b VYGL_AI_BASE_URL=$QWEN_URL VYGL_AI_API_KEY=$QWEN_KEY; python $R/scripts/verify_wrap.py verify --in $1 --out $2 --concurrency 4 --rpm 400 ) > $3 2>&1; }
for t in heldout-G dev-G; do
  [ -s $G/$t.findings.json ] || python $R/scripts/cve_verify_v2.py emit $t >> $G/run.log 2>&1
  [ -s $G/$t.verdicts.json ] || glm $G/$t.findings.json $G/$t.verdicts.json $G/verify.$t.log
  python $R/scripts/cve_verify_v2.py score $t >> $G/run.log 2>&1
  cp $G/$t.findings.json $Q/$t.findings.json
  [ -s $Q/$t.verdicts.json ] || qwen $Q/$t.findings.json $Q/$t.verdicts.json $Q/verify.$t.log
  CVE_VERIFY_OUT=$Q python $R/scripts/cve_verify_v2.py score $t >> $Q/run.log 2>&1
done
[ -s $P/gitlab.verdicts.json ] || glm $P/gitlab.findings.json $P/gitlab.verdicts.json $P/verify.gitlab.log
[ -s $P/qwen/gitlab.verdicts.json ] || qwen $P/gitlab.findings.json $P/qwen/gitlab.verdicts.json $P/qwen/verify.gitlab.log
echo GITLAB_VERIFY_COMPLETE >> $R/out/gitlab/done.log
