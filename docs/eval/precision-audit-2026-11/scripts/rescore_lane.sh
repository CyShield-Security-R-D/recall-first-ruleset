#!/bin/sh
# One lane of the v3 rescoring. Each item: <corpus> <side> <run>. Skips items already done.
#   rescore_lane.sh "heldout C r1" "heldout G r1" ...
R=/home/user/vygl_evaluation; cd $R; O=$R/out/final-v3; mkdir -p $O
PY=$R/.venv/bin/python; S=$R/scripts/score_side.py
SG=$R/work/vygl-rules/vendor/semgrep-rules; GL=$R/rulesets-ext/gitlab-by-lang
for item in "$@"; do
  set -- $item; c=$1; k=$2; r=$3
  case $c in
    heldout) GT=$R/heldout/h1/stage4/heldout.yaml; CR=$R/heldout/h1/vendor_cve ;;
    heldout24) GT=$R/heldout/h1/stage4/stages2-4.yaml; CR=$R/heldout/h1/vendor_cve ;;
    dev) GT=$(ls $R/work/vygl-rules/benchmark/groundtruth/cve/*.yaml); CR=$R/work/vygl-rules/vendor/cve ;;
  esac
  D=$O/$c-$k-$r; [ -s $D/summary.json ] && continue
  case $k in
    A)  $PY $S --name vygl --root $R/out/parity/rules-A/rules --engine opengrep --cve-root $CR --run-dir $D --ablate-audit $GT ;;
    B)  $PY $S --name vygl --root $R/out/parity/rules-B/rules --engine opengrep --cve-root $CR --run-dir $D --ablate-audit $GT ;;
    Bp) $PY $S --name vygl --root $R/out/parity/rules-Bp/rules --engine opengrep --cve-root $CR --run-dir $D --ablate-audit $GT ;;
    C)  $PY $S --name semgrep-rules --root $SG --engine semgrep --security-only --cve-root $CR --run-dir $D $GT ;;
    Cp) $PY $S --name semgrep-rules --root $SG --engine opengrep --security-only --cve-root $CR --run-dir $D $GT ;;
    G)  $PY $S --name gitlab-sast-rules --root $GL --engine semgrep --security-only --cve-root $CR --run-dir $D $GT ;;
  esac > $D.log 2>&1
  echo "$c $k $r done $(date)" >> $O/done.log
done
