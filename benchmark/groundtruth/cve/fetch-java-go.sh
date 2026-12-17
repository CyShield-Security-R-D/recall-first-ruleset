#!/usr/bin/env bash
# Shallow-fetch every Java/Go CVE corpus entry at BOTH commits.
#
#   vendor/cve/<CVE-ID>/vuln   -> code as it is at vuln_commit (parent of the fix)
#   vendor/cve/<CVE-ID>/fix    -> code as it is at fix_commit
#
# Usage:
#   ./fetch-java-go.sh                 # fetch everything into ./vendor/cve
#   ./fetch-java-go.sh /path/to/vendor # choose the vendor root (or VENDOR=/path)
#   NO_GIT_PROXY=1 ./fetch-java-go.sh  # ignore a configured http.proxy for these fetches
#   ./fetch-java-go.sh CVE-2026-76904 CVE-2026-8462   # fetch only these ids
#
# Each checkout is a depth-1 fetch of one commit, so it costs one tree, not a
# clone. Already-populated directories are skipped, so re-running is cheap.

set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENDOR="${VENDOR:-vendor/cve}"

# First positional arg may be a vendor root (anything that is not a CVE/GHSA id),
# matching the calling convention of fetch-python-php.sh in this directory.
if [ $# -gt 0 ] && [[ "$1" != CVE-* && "$1" != GHSA-* ]]; then
  VENDOR="$1"; shift
fi
ONLY=("$@")

# A globally configured git http.proxy that is not reachable makes every fetch
# fail with "Failed to connect". NO_GIT_PROXY=1 bypasses it for this run only.
GITOPT=()
if [ "${NO_GIT_PROXY:-0}" = "1" ]; then
  GITOPT=(-c http.proxy= -c https.proxy=)
fi

emit_table() {
  python3 - "$HERE/java.yaml" "$HERE/go.yaml" <<'PY'
import sys, yaml
for path in sys.argv[1:]:
    with open(path) as fh:
        doc = yaml.safe_load(fh)
    for e in doc.get("entries", []):
        print(e["id"], e["repo"], e["vuln_commit"], e["fix_commit"])
PY
}

fetch_one() {
  # $1=dir  $2=repo  $3=sha
  local dir="$1" repo="$2" sha="$3"
  if [ -e "$dir/.git" ]; then
    echo "    skip (already fetched): $dir"
    return 0
  fi
  rm -rf "$dir"
  mkdir -p "$(dirname "$dir")"
  git init -q "$dir" >/dev/null 2>&1 || return 1
  git -C "$dir" remote add origin "$repo" || return 1
  [ ${#GITOPT[@]} -gt 0 ] && git -C "$dir" config http.proxy ""
  # --depth 1 of a single commit; the commit object still records its parent sha.
  if ! git "${GITOPT[@]}" -C "$dir" fetch -q --depth 1 origin "$sha"; then
    echo "    FETCH FAILED (server may refuse single-commit fetch): $repo@$sha" >&2
    rm -rf "$dir"
    return 1
  fi
  git -C "$dir" checkout -q FETCH_HEAD || return 1
  return 0
}

wanted() {
  [ ${#ONLY[@]} -eq 0 ] && return 0
  local id="$1" x
  for x in "${ONLY[@]}"; do [ "$x" = "$id" ] && return 0; done
  return 1
}

ok=0; failed=0
while read -r id repo vuln fix; do
  [ -z "${id:-}" ] && continue
  wanted "$id" || continue
  echo "== $id  $repo"
  fetch_one "$VENDOR/$id/vuln" "$repo" "$vuln" && fetch_one "$VENDOR/$id/fix" "$repo" "$fix"
  if [ $? -eq 0 ]; then ok=$((ok+1)); else failed=$((failed+1)); fi
done < <(emit_table)

echo
echo "fetched: $ok entry pairs, failed: $failed  (root: $VENDOR)"
[ "$failed" -eq 0 ]
