#!/bin/sh
R=/home/user/vygl_evaluation; cd $R
for c in heldout dev; do for s in A B C G; do
  .venv/bin/python scripts/scorer_parity.py $c $s >> out/parity/summary.log 2>&1
done; done
echo PARITY_COMPLETE >> out/parity/summary.log
