#!/bin/sh
# Step 5: single rerun on the development CVE corpus. A = 0.4.1, B = post-audit (14fd961).
# Each side: vygl on opengrep, vygl without the audit tier, semgrep-rules on semgrep (C).
# B additionally: semgrep-rules on opengrep (C', engine control).
export PATH=/home/user/vygl_evaluation/bin:/home/user/vygl_evaluation/.venv/bin:$PATH
R=/home/user/vygl_evaluation
for n in B A; do
  cd $R/bench/$n/dev && python benchmark/score_cve.py --compare --ablate-audit --no-cache \
     --run-dir $R/out/final/dev-cve-$n --label dev-cve-$n > $R/out/final/dev-cve-$n.log 2>&1
done
cd $R/bench/B/dev && python benchmark/score_cve.py --compare --oracle-engine opengrep --no-cache \
     --run-dir $R/out/final/dev-cve-Cprime --label dev-cve-Cprime > $R/out/final/dev-cve-Cprime.log 2>&1
