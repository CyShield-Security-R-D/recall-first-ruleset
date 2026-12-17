#!/usr/bin/env bash
# Fetch the pre-fix / post-fix trees for every entry in javascript.yaml.
#
# Generated from javascript.yaml - regenerate rather than hand-editing.
#
#   ./fetch-javascript.sh                 # fetch everything into ./vendor/cve
#   ./fetch-javascript.sh /tmp/cve        # fetch everything into /tmp/cve
#   ./fetch-javascript.sh CVE-2024-12905  # fetch only the named entries
#   VENDOR_DIR=/tmp/cve ./fetch-javascript.sh
#
# Each entry lands in:
#   $VENDOR_DIR/<CVE-ID>/vuln   <- parent of the fix; the code IS vulnerable here
#   $VENDOR_DIR/<CVE-ID>/fix    <- the maintainers' fix
#
# If your ~/.gitconfig sets an http.proxy that is not reachable, run with
# CVE_FETCH_NO_PROXY=1 to neutralise it for this script only.

set -uo pipefail

# First argument may be the vendor root (matching the sibling fetch scripts);
# any remaining CVE-* arguments restrict the run to those entries.
VENDOR_DIR="${VENDOR_DIR:-vendor/cve}"
if [ $# -gt 0 ] && [ "${1#CVE-}" = "$1" ]; then
  VENDOR_DIR="$1"; shift
fi

GIT=(git)
if [ -n "${CVE_FETCH_NO_PROXY:-}" ]; then
  GIT=(git -c http.proxy= -c https.proxy=)
fi

# CVE-ID|repo|vuln_commit|fix_commit
ENTRIES="
CVE-2023-26136|https://github.com/salesforce/tough-cookie|f06b72d1d447f33dfa6222c0a3c0c5e063558248|12d474791bb856004e858fdb1c47b7608d09cf6e
CVE-2026-85063|https://github.com/adaltas/node-csv|1d4ed3b24327d65dae4610f3ec643de8ce56d3fb|eb4d1484589c976dcb977db8dd0b90e015a6f66e
CVE-2026-84368|https://github.com/hapijs/joi|566e73fa58e72f0a1dcbb3b110ee2f49f33aece3|8d0b808f3e874d28f9078f61b7742290989afb36
CVE-2026-73088|https://github.com/browserslist/browserslist|f2931a3ff2a3a31abf84ef01a7400b270aad6405|f9914ad9effc865ccc27d816255625890b31ca51
CVE-2024-12905|https://github.com/mafintosh/tar-fs|7ce355d649e47d0c79ec092bb926d325884916b0|a1dd7e7c7f4b4a8bd2ab60f513baca573b44e2ed
CVE-2025-48387|https://github.com/mafintosh/tar-fs|e4a7a401e80267247b8e9e39d8e5ba82c4fe2f7b|647447b572bc135c41035e82ca7b894f02b17f0f
CVE-2026-59149|https://github.com/mockoon/mockoon|cf1c8f414996bc0f14467da884fd2c82b8d09024|b42bdfb7f82e83f0e81bea8e6fe41adf5ec82585
CVE-2026-84365|https://github.com/honojs/hono|9c28d724c5a7fb086ebaa812fdc1ad6e957c63bc|3a67f7f3997e1437d108f7bcba2dbcee2df69221
CVE-2025-30208|https://github.com/vitejs/vite|50641d94af23a9d397b7f9b5cbf07cc5de5355fb|315695e9d97cc6cfa7e6d9e0229fb50cdae3d9f4
CVE-2024-56334|https://github.com/sebhildebrandt/systeminformation|51c7698b91789e00d2308c9f95249ca3bb27a176|f7af0a67b78e7894335a6cad510566a25e06ae41
CVE-2026-59960|https://github.com/argos-ci/argos-javascript|1787fe78cba46f408493e02114150f2d73f47fa4|8355f3af3be3f4fe361d58a688d21535cf672717
CVE-2026-55849|https://github.com/CycloneDX/cyclonedx-node-npm|79704d50e4e05df0a9138f69148bb32fccb51583|9f646253f4263d8644dadb86e5597fad996f688f
CVE-2024-21534|https://github.com/JSONPath-Plus/JSONPath|f20be141062453c26281e8d5ee8684cad62a1e35|6b2f1b4c234292c75912b790bf7e2d7339d4ccd3
CVE-2024-21511|https://github.com/sidorares/node-mysql2|2efd6ab397a1af0ae2b198c6761473ccfbcd8da5|7d4b098c7e29d5a6cb9eac2633bfcc2f0f1db713
CVE-2024-4367|https://github.com/mozilla/pdf.js|90d4b9c2c0df7cadbd5c2388431b208f08da1ed6|85e64b5c16c9aaef738f421733c12911a441cec6
CVE-2024-43796|https://github.com/expressjs/express|125bb742a38cd97938a3932b47cc301e41c31f5d|54271f69b511fea198471e6ff3400ab805d6b553
CVE-2024-43799|https://github.com/pillarjs/send|b69cbb3dc4c09c37917d08a4c13fcd1bac97ade5|ae4f2989491b392ae2ef3b0015a019770ae65d35
CVE-2024-43800|https://github.com/expressjs/serve-static|9b5a12a76f4d70530d2d2a8c7742e9158ed3c0a4|0c11fad159898cdc69fd9ab63269b72468ecaf6b
CVE-2024-11831|https://github.com/yahoo/serialize-javascript|02499c0adfb40f48e1ebdcbe6fffc83b162b95e9|f27d65d3de42affe2aac14607066c293891cec4e
CVE-2024-53382|https://github.com/PrismJS/prism|f894dc2cbb507f565a046fed844fd541f07aa191|8e8b9352dac64457194dd9e51096b4772532e53d
CVE-2024-34351|https://github.com/vercel/next.js|18200a849b8feb74de3fc51583731d49cba3ce2b|8f7a6ca7d21a97bc9f7a1bbe10427b5ad74b9085
CVE-2026-63004|https://github.com/Unleash/unleash|b9f3217d327f24094b4352130baa30387f85cffe|2100db76af3473f13e6fb40096cf17a9c2b741a1
CVE-2023-42282|https://github.com/indutny/node-ip|5dc3b2f3f4b4690fa9a918fa5085b6fca9979fca|6a3ada9b471b09d5f0f5be264911ab564bf67894
CVE-2026-29793|https://github.com/feathersjs/feathers|ddb9b9c558563ebd60ac1596da38b05bb54592db|163e664f231a57041034c852b80525fc5c8cf68d
CVE-2024-53900|https://github.com/Automattic/mongoose|b34aba65bd64540e330665477f542eb79c877909|c9e86bff7eef477da75a29af62a06d41a835a156
CVE-2026-54658|https://github.com/hypequery/hypequery|7a9ef6bf4867ef231067ee70b94cad1b2cbc8add|4dfa9d77d70a08b970e722268b75ca7d13db0bdf
CVE-2026-47720|https://github.com/frangoteam/FUXA|193a888f8e3f805325072829b1644a2c768c948b|b78f6159d02a56ce5ff48207feb936afb3534fc8
CVE-2026-69240|https://github.com/sequelize/sequelize|b9e71a7af57568dd85b8a2fdaac59b96ce0f0e95|5deadd2410ae9136a21fb652db206d27bb715f26
CVE-2024-21538|https://github.com/moxystudio/node-cross-spawn|9521e2da94d94998f948e0455903e62d87884600|5ff3a07d9add449021d806e45c4168203aa833ff
CVE-2024-45296|https://github.com/pillarjs/path-to-regexp|ac4c2345622a10a09c7ec229e3c29740935d67d7|29b96b4a1de52824e1ca0f49a701183cc4ed476f
CVE-2024-29041|https://github.com/expressjs/express|567c9c665d0de4c344b8e160146050770233783c|0867302ddbde0e9463d0564fea5861feb708c2dd
CVE-2026-49352|https://github.com/decolua/9router|1fd313264727c23ad5d4edc108a135ec4f2dad59|fe3ce25ae3cda48c0702c2d452e17f6ec214009d
CVE-2025-69971|https://github.com/frangoteam/FUXA|814f96f1b8d15cdc14348029c9e9423f557561bc|c7e74e0ffc688130c0f02489d4f4946bead6403f
CVE-2026-59730|https://github.com/withastro/astro|014296439e084384432e13f2e5b192b0f595045d|eb6f97e391ee587747e37609c255c7cd4b9cce3c
"

fetch_one () {
  local dir="$1" repo="$2" sha="$3"

  if [ -e "$dir/.git" ] && [ "$("${GIT[@]}" -C "$dir" rev-parse HEAD 2>/dev/null)" = "$sha" ]; then
    echo "    already at $sha"
    return 0
  fi

  rm -rf "$dir"
  mkdir -p "$(dirname "$dir")"

  "${GIT[@]}" init -q "$dir" \
    && "${GIT[@]}" -C "$dir" remote add origin "$repo" \
    && "${GIT[@]}" -C "$dir" fetch -q --depth 1 origin "$sha" \
    && "${GIT[@]}" -C "$dir" checkout -q FETCH_HEAD
  local rc=$?

  if [ $rc -ne 0 ]; then
    echo "    FAILED $repo @ $sha" >&2
    rm -rf "$dir"
    return 1
  fi
  return 0
}

want () {
  [ $# -eq 0 ] && return 0
  local id="$1"; shift
  for w in "$@"; do [ "$id" = "$w" ] && return 0; done
  return 1
}

ok=0; failed=0; skipped=0
while IFS='|' read -r id repo vuln fix; do
  [ -z "${id:-}" ] && continue
  if ! want "$id" "$@"; then skipped=$((skipped+1)); continue; fi

  echo "== $id  $repo"
  echo "  vuln $vuln"
  if fetch_one "$VENDOR_DIR/$id/vuln" "$repo" "$vuln"; then ok=$((ok+1)); else failed=$((failed+1)); fi
  echo "  fix  $fix"
  if fetch_one "$VENDOR_DIR/$id/fix"  "$repo" "$fix";  then ok=$((ok+1)); else failed=$((failed+1)); fi
done <<< "$ENTRIES"

echo
echo "checkouts ok: $ok   failed: $failed   entries skipped: $skipped"
[ "$failed" -eq 0 ] || exit 1
