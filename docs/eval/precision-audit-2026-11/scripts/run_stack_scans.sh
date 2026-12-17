#!/bin/sh
# Stack comparison on the production snapshot: Checkov (IaC half of the vygl stack) and the
# parts of semgrep-rules left out of the application-code scan (IaC, config, generic).
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH; O=$R/out/prod-stack; mkdir -p $O/checkov $O/semgrep-infra
for repo in $R/prod/*/; do n=$(basename $repo)
  [ -s $O/checkov/$n.json ] || checkov -d $repo -o json --quiet --compact --skip-path vendor --skip-path .git --skip-download > $O/checkov/$n.json 2> $O/checkov/$n.stderr
done
echo CHECKOV_DONE >> $O/done.log
SR=$R/work/vygl-rules/vendor/semgrep-rules
CFG=""; for l in dockerfile terraform yaml generic json bash html; do [ -d $SR/$l ] && CFG="$CFG --config $SR/$l"; done
for repo in $R/prod/*/; do n=$(basename $repo); [ -s $O/semgrep-infra/$n.json ] && continue
  semgrep scan --json --metrics off --disable-version-check --exclude vendor --exclude .git --timeout 45 --timeout-threshold 3 \
    --max-target-bytes 3000000 --max-memory 3500 --jobs 3 $CFG $repo > $O/semgrep-infra/$n.json 2> $O/semgrep-infra/$n.stderr
done
echo STACK_COMPLETE >> $O/done.log
