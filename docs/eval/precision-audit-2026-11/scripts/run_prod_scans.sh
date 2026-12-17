#!/bin/sh
# Production snapshot (prod/, see prod/SNAPSHOT.tsv): vygl-rules 0.4.1 (A), audited
# 14fd961 (B) on opengrep with production flags; semgrep-rules b26496d on semgrep with the
# flags of scripts/run_scans.sh. .git directories excluded for all.
R=/home/user/vygl_evaluation; export PATH=$R/bin:$R/.venv/bin:$PATH; O=$R/out/prod; mkdir -p $O/semgrep
python $R/scripts/scan_repos_final.py --corpus prod --rules $R/bench/B/dev/rules --out $O/vygl-B > $O/vygl-B.log 2>&1
python $R/scripts/scan_repos_final.py --corpus prod --rules $R/bench/A/dev/rules --out $O/vygl-A > $O/vygl-A.log 2>&1
SR=$R/work/vygl-rules/vendor/semgrep-rules
CFG=""; for l in c csharp go java javascript kotlin php python ruby rust scala swift typescript solidity; do [ -d $SR/$l ] && CFG="$CFG --config $SR/$l"; done
for repo in $R/prod/*/; do n=$(basename $repo); [ -s $O/semgrep/$n.json ] && continue
  semgrep scan --json --metrics off --disable-version-check --exclude vendor --exclude .git --timeout 45 --timeout-threshold 3 \
    --max-target-bytes 3000000 --max-memory 3500 --jobs 3 $CFG $repo > $O/semgrep/$n.json 2> $O/semgrep/$n.stderr
  echo "$n done" >> $O/semgrep.log
done
echo COMPLETE >> $O/semgrep.log
