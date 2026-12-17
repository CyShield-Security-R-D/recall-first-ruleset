#!/bin/sh
# GitLab SAST rules (sast-rules @ 83144bd, 17 Nov 2026) on the same corpora, semgrep 1.173.0.
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH; O=$R/out/gitlab; mkdir -p $O/prod
G=$R/rulesets-ext/gitlab-by-lang
python $R/scripts/score_side.py --name gitlab-sast-rules --root $G --engine semgrep --cve-root $R/heldout/h1/vendor_cve --run-dir $O/heldout $R/heldout/h1/stage4/heldout.yaml > $O/heldout.log 2>&1
python $R/scripts/score_side.py --name gitlab-sast-rules --root $G --engine semgrep --cve-root $R/work/vygl-rules/vendor/cve --run-dir $O/dev $R/bench/B/dev/benchmark/groundtruth/cve/*.yaml > $O/dev.log 2>&1
CFG=""; for l in c cpp csharp go java javascript kotlin php python ruby scala swift; do CFG="$CFG --config $G/$l"; done
for repo in $R/prod/*/; do n=$(basename $repo); [ -s $O/prod/$n.json ] && continue
  semgrep scan --json --metrics off --disable-version-check --exclude vendor --exclude .git --timeout 45 --timeout-threshold 3 \
    --max-target-bytes 3000000 --max-memory 3500 --jobs 3 $CFG $repo > $O/prod/$n.json 2> $O/prod/$n.stderr
done
echo GITLAB_COMPLETE >> $O/done.log
