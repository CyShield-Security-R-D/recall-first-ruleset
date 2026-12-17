#!/bin/sh
# Resume the v3 rescoring after the 9 Dec 2026 reboot (lane had finished heldout A/B/C/G and
# dev A/B for r1; dev C r1 was cut off mid-scan and restarts from scratch).
# r1 for the parity sides first; then wait until glm_cve_v3.sh has run the parity gate, so
# its scans do not compete with this lane's; then the remaining r1 items and the r2 pass.
R=/home/user/vygl_evaluation; cd $R
sh scripts/rescore_lane.sh "dev C r1" "dev G r1"
until grep -qE 'parity passed|PARITY FAILED' out/cve-verify-v3/progress.log 2>/dev/null; do sleep 120; done
sh scripts/rescore_lane.sh "heldout24 Bp r1" "heldout Cp r1" "dev Cp r1" \
  "heldout A r2" "heldout B r2" "heldout C r2" "heldout G r2" "dev A r2" "dev B r2" "dev C r2" "dev G r2"
echo "RESCORE_V3_COMPLETE $(date)" >> out/final-v3/done.log
