#!/bin/bash
# Wait until the OpenRouter account has enough free balance, then resume one model's runs
# with run_openrouter_verify.sh (ONLY=<tag>), which skips every set that already has a
# verdict file. Written after the dsv41flash runs stopped on 9 Dec: the account balance ran
# out at about 20:50 and every call after that failed with HTTP 402 (see the run log).
#   OR_KEY=... resume_openrouter_when_funded.sh <tag> [min balance in USD, default 8]
# The minimum covers the remaining calls (production vygl-A, three runs: about $3.6-5.7) plus
# OpenRouter's per-call reservation of the model's full output length (24 calls in flight).
# The balance is read from /api/v1/credits (total_credits - total_usage) every 5 minutes;
# reading it costs nothing. Gives up after 7 days. Key from the environment only.
R=/home/user/vygl_evaluation; cd $R
LOG=$R/out/verify-openrouter.log
TAG=${1:?tag}; MIN=${2:-8}
[ -n "$OR_KEY" ] || { echo "resume $TAG: OR_KEY not set" >> $LOG; exit 1; }
balance() {
  curl -s --max-time 30 https://openrouter.ai/api/v1/credits -H "Authorization: Bearer $OR_KEY" |
    python3 -c 'import json,sys; d=json.load(sys.stdin)["data"]; print("%.2f" % (d["total_credits"]-d["total_usage"]))' 2>/dev/null
}
echo "resume $TAG: waiting for an OpenRouter balance of at least \$$MIN ($(date))" >> $LOG
deadline=$(( $(date +%s) + 7*24*3600 ))
while :; do
  b=$(balance)
  if [ -n "$b" ] && python3 -c "import sys; sys.exit(0 if float('$b') >= float('$MIN') else 1)"; then
    echo "resume $TAG: balance \$$b, starting ($(date))" >> $LOG
    ONLY=$TAG exec bash $R/scripts/run_openrouter_verify.sh
  fi
  [ $(date +%s) -ge $deadline ] && { echo "resume $TAG: gave up after 7 days, last balance \$${b:-unknown} ($(date))" >> $LOG; exit 1; }
  sleep 300
done
