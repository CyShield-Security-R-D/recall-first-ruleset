#!/bin/sh
# Rescore after the harness correction of 22 Nov (TypeScript targets also get the
# JavaScript rule directory, for every ruleset). Same rules, same trees, same scorer.
export PATH=/home/user/vygl_evaluation/bin:/home/user/vygl_evaluation/.venv/bin:$PATH
R=/home/user/vygl_evaluation; O=$R/out/final-tsfix; mkdir -p $O
for t in heldout dev; do
  tag=$t; [ $t = dev ] && tag=dev-cve
  for n in B A; do
    cd $R/bench/$n/$t && python benchmark/score_cve.py --compare --ablate-audit --no-cache \
       --run-dir $O/$tag-$n --label $tag-$n > $O/$tag-$n.log 2>&1
  done
  cd $R/bench/B/$t && python benchmark/score_cve.py --compare --oracle-engine opengrep --no-cache \
       --run-dir $O/$tag-Cprime --label $tag-Cprime > $O/$tag-Cprime.log 2>&1
done
