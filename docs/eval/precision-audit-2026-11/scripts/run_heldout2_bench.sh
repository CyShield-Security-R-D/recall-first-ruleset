#!/bin/sh
# Held-out H1 stages 2-4 (188 cases), single scoring run, corrected harness.
# A = 0.4.1, B = 14fd961, Bp = 6d93193 (B-prime); each with and without the audit tier,
# semgrep-rules on semgrep (C, in the B run) and on opengrep (C', separate run).
export PATH=/home/user/vygl_evaluation/bin:/home/user/vygl_evaluation/.venv/bin:$PATH
R=/home/user/vygl_evaluation; O=$R/out/final-h2; mkdir -p $O
cd $R/bench/B/heldout2 && python benchmark/score_cve.py --compare --ablate-audit --no-cache --run-dir $O/heldout2-B --label heldout2-B > $O/heldout2-B.log 2>&1
for n in Bp A; do
  cd $R/bench/$n/heldout2 && python benchmark/score_cve.py --ablate-audit --no-cache --run-dir $O/heldout2-$n --label heldout2-$n > $O/heldout2-$n.log 2>&1
done
cd $R/bench/B/heldout2 && python benchmark/score_cve.py --compare --oracle-engine opengrep --no-cache --run-dir $O/heldout2-Cprime --label heldout2-Cprime > $O/heldout2-Cprime.log 2>&1
