#!/bin/sh
# Step 5: the single scoring run on held-out H1 stage 1 (64 CVEs). A = 0.4.1, B = 14fd961.
export PATH=/home/user/vygl_evaluation/bin:/home/user/vygl_evaluation/.venv/bin:$PATH
R=/home/user/vygl_evaluation
for n in B A; do
  cd $R/bench/$n/heldout && python benchmark/score_cve.py --compare --ablate-audit --no-cache \
     --run-dir $R/out/final/heldout-$n --label heldout-$n > $R/out/final/heldout-$n.log 2>&1
done
cd $R/bench/B/heldout && python benchmark/score_cve.py --compare --oracle-engine opengrep --no-cache \
     --run-dir $R/out/final/heldout-Cprime --label heldout-Cprime > $R/out/final/heldout-Cprime.log 2>&1
