#!/usr/bin/env bash
# Shallow-fetch every CVE corpus repo at both its vulnerable and fixed commit.
#   vendor/cve/<CVE-ID>/vuln  -> the parent of the fix (code IS vulnerable here)
#   vendor/cve/<CVE-ID>/fix   -> the maintainers' fix
# Only the two named commits are downloaded, never the full history.
#
# Usage:  ./fetch-python-php.sh [vendor-root]     (default: ./vendor/cve)
set -u
ROOT="${1:-vendor/cve}"
FAILED=0

fetch_one() {
  local dir="$1" repo="$2" sha="$3"
  if [ -e "$dir/.git" ] && [ "$(git -C "$dir" rev-parse HEAD 2>/dev/null)" = "$sha" ]; then
    echo "  = $dir already at $sha"; return 0
  fi
  rm -rf "$dir"; mkdir -p "$dir"
  git init -q "$dir" || return 1
  git -C "$dir" remote add origin "$repo" || return 1
  git -C "$dir" fetch -q --depth 1 origin "$sha" || return 1
  git -C "$dir" checkout -q FETCH_HEAD || return 1
}

pair() {
  local id="$1" repo="$2" vuln="$3" fix="$4"
  echo "== $id  $repo"
  fetch_one "$ROOT/$id/vuln" "$repo" "$vuln" || { echo "  !! vuln fetch failed: $id"; FAILED=$((FAILED+1)); }
  fetch_one "$ROOT/$id/fix"  "$repo" "$fix"  || { echo "  !! fix  fetch failed: $id"; FAILED=$((FAILED+1)); }
}

# ---------- python (30 entries) ----------
pair CVE-2026-9856 https://github.com/huggingface/transformers 47949d3a0e1cf9248f2a3eb3cd0deb12ee37b9e9 eaaaf8494dd5386634ae37d1d122212fdc315be5
pair CVE-2024-3568 https://github.com/huggingface/transformers 115ac94d062b1950467ac3dd521e2cd504f626db 693667b8ac8138b83f8adb6522ddaf42fa07c125
pair CVE-2026-55509 https://github.com/mar10/wsgidav 67abdbd7d622fcf29aefdfbd0c9910de9e0c8b3d 6f35776c9188f130ab044ce557015d51aaa83500
pair CVE-2025-55156 https://github.com/pyload/pyload a123accec0618798db77f9f5bc66838b741d9f58 134edcdf6e2a10c393743c254da3d9d90b74258f
pair CVE-2024-5225 https://github.com/BerriAI/litellm 1ec2ba186f9ad56049397ed3cef3dd2ce119c8d1 f75c15d6cd535aa78014378ad532de1df6be2f56
pair CVE-2025-14287 https://github.com/mlflow/mlflow c0a2f87e7a6264f6fb356c1e40ff4e4e8b41d6a5 8b8792a7034fb33a14b0b31cabcaa9b912d3485f
pair CVE-2024-0815 https://github.com/PaddlePaddle/Paddle 22cf91f365b39c8dd6798411e68b8cc9e45b071b 4c0888d7b8f10405e2e79adc41c224264f93e816
pair CVE-2024-6345 https://github.com/pypa/setuptools 4a0a9ce587515edce83ab97aa5c7943c045ac180 88807c7062788254f654ea8c03427adc859321f0
pair CVE-2024-21520 https://github.com/encode/django-rest-framework fe92f0dd0d4c587eed000c7de611ddbff241bd6a 3b41f0124194430da957b119712978fa2266b642
pair CVE-2024-27306 https://github.com/aio-libs/aiohttp ed43040613988fc4666109aca82a5180ff165df5 28335525d1eac015a7e7584137678cbb6ff19397
pair CVE-2023-27494 https://github.com/streamlit/streamlit 381774112899b3949d2389884e29fea852c50905 afcf880c60e5d7538936cc2d9721b9e1bc02b075
pair CVE-2026-75526 https://github.com/django-cms/django-cms 27b1f6313232ea7806b25dc8a207dabf3a8f6d29 b56a568844ff3702495945f73a31d0868285bf88
pair CVE-2024-23334 https://github.com/aio-libs/aiohttp 33ccdfb0a12690af5bb49bda2319ec0907fa7827 1c335944d6a8b1298baf179b7c0b3069f10c514b
pair CVE-2023-51232 https://github.com/dagster-io/dagster 0f61971eb67b722f9cc85950671c93be5635e908 dbb064c2ddda74265b8174edd9775e1302ca6ba0
pair CVE-2025-47273 https://github.com/pypa/setuptools d8390feaa99091d1ba9626bec0e4ba7072fc507a 250a6d17978f9f6ac3ac887091f2d32886fbbb0b
pair CVE-2024-24590 https://github.com/clearml/clearml b78e9b904742073b30558ee06d417770aed0bc4d e506831599bd8e072e5e54266abfccdfbe4be2ac
pair CVE-2024-9701 https://github.com/kedro-org/kedro d6f8ae564d90989ec664814fb381f8cc55681932 66e5e074b2789469550370f370c8b486f638d975
pair CVE-2025-6984 https://github.com/langchain-ai/langchain-community 6057ba567d4339b48acbffb55f0885dcd05a0892 e842452108089524e22c3a2ced851c021884556f
pair CVE-2023-6940 https://github.com/mlflow/mlflow 119eef6a0a8008eeb5820f41a5b7afcb92f2d118 5139b1087d686fa52e2b087e09da66aff86297b1
pair CVE-2026-37004 https://github.com/BerriAI/litellm 3a6db708ce9d7f47a99d3143412100807af3db8b d910a95661fce3cdd36f3b06c03ecf9c46c6457c
pair CVE-2026-35187 https://github.com/pyload/pyload 6925e4254a610ad133c4a87d8cc5a3e359188337 4032e57d61d8f864e39f4dcfdb567527a50a9e1f
pair CVE-2024-1183 https://github.com/gradio-app/gradio a807ede818e0690949aca41020e75a96f0110ece 2ad3d9e7ec6c8eeea59774265b44f11df7394bb4
pair CVE-2024-1561 https://github.com/gradio-app/gradio 53b95f8683bf80579fc5c242dfdfb74143e0c235 24a583688046867ca8b8b02959c441818bdb34a2
pair CVE-2026-12481 https://github.com/keras-team/keras 5798af8d3ba329511acced3cd622e863e42fe2ec 55888d3becbdbb45dc16a55b489900f911e2dde5
pair CVE-2026-5422 https://github.com/jupyter-server/jupyter_server 5869e779566352371904d0aed9407265148c0f78 0d829f2c35a481c3b24ecbe1e25a6f79954e88f2
pair CVE-2024-8859 https://github.com/mlflow/mlflow 35b21a9c7a8394a0e63ff395ba3103285d2714d8 7791b8cdd595f21b5f179c7b17e4b5eb5cbbe654
pair CVE-2023-40587 https://github.com/Pylons/pyramid 9cd83a205057d2c4ae06571f369852feac567c49 347d7750da6f45c7436dd0c31468885cc9343c85
pair CVE-2024-22195 https://github.com/pallets/jinja d84a1743e4158733222105ff3b9c9d5da108868f 716795349a41d4983a9a4771f7d883c96ea17be7
pair CVE-2023-6974 https://github.com/mlflow/mlflow 65cfc3ce8f53234e21d5da1f01d680bd88cfcd94 8174250f83352a04c2d42079f414759060458555
pair CVE-2023-49736 https://github.com/apache/superset 2f468900c87c6d384d928815cf85e572215b81c5 1d403dab9822a8cee6108669c53e53fad881c751

# ---------- php (16 entries) ----------
pair CVE-2026-33770 https://github.com/WWBN/AVideo 33ea2beec7c21bb20699a376098d62cedda25151 994cc2b3d802b819e07e6088338e8bf4e484aae4
pair CVE-2026-49273 https://github.com/mantisbt/mantisbt e7041ecc80c8d35f76a7ea1027a8a231244f7dc5 78c0af63d1fe0118004744cab21ca3bf2cea0f5c
pair CVE-2026-33479 https://github.com/WWBN/AVideo d1bc1695edd9ad4468a48cea0df6cd943a2635f3 087dab8841f8bdb54be184105ef19b47c5698fcb
pair CVE-2026-21450 https://github.com/bagisto/bagisto 43fdebc2468323e715f71045fcc29c7d693beb70 3f294b4837595929107d9c1bbd6d5b1222ef9fea
pair CVE-2026-33354 https://github.com/WWBN/AVideo 206d38e97b8c854771bb2907b13f9f36e8bcf874 59bbd601a3f65a5b18c1d9e4eb11471c0a59214f
pair CVE-2026-55474 https://github.com/grokability/snipe-it 2a32f7d372b2ce379eee5329d985e5efb5004549 cd69a7ea53e030e6e05f08be18daac672c8c4121
pair CVE-2025-54138 https://github.com/librenms/librenms e8cb694453826e8061ee71337e539473d51201a2 ec89714d929ef0cf2321957ed9198b0f18396c81
pair CVE-2026-33351 https://github.com/WWBN/AVideo db12d4c0141d40bfabd1e82577e8c4a3d044cd84 d0c54960389eeb85e76caed5a257ae90e6a739f2
pair CVE-2026-32812 https://github.com/Admidio/admidio 946268e4aef8279110480672b4b0645cfd03f85e f6b7a966abe4d75e9f707d665d7b4b5570e3185a
pair CVE-2026-52881 https://github.com/mantisbt/mantisbt 0f32ceabadc745239754962df91a51d5d51e3fd7 297773fbb238c39a153bd888431b41a176132098
pair CVE-2026-62944 https://github.com/mantisbt/mantisbt 5f7bc4b9529c8e9982b323ac950ec4ef335153e1 bdd0e364f62759de272dfd4c89b4f51d27be9daa
pair CVE-2025-47778 https://github.com/sulu/sulu eb5457bcc0bcb8703d1c51f81e12dae797628a80 02f52fca04eb9495b9b4a0c5cc64cf23bc27f544
pair CVE-2023-38490 https://github.com/getkirby/kirby 7a0a2014c69fdb925ea02f30e7793bb50115e931 277b05662d2b67386f0a0f18323cf68b30e86387
pair CVE-2026-45077 https://github.com/symfony/symfony c5a2ee30e4049191b75cfdc16a0fc1eaeab9945a 0891b2f293896c488e26943dc034334364b77fc4
pair CVE-2023-5318 https://github.com/microweber/microweber 6296121c5e71280a1a1cc63983c910c7024f0cca c48b34dfd6cae7a55b452280d692dc62512574b0
pair CVE-2024-34515 https://github.com/spatie/image-optimizer a6399192ad0f35f210c26ed6fda861d7818d6d69 89847b55fbb44b3bcde0283bff8cc5abb5e51b82

if [ "$FAILED" -ne 0 ]; then
  echo "$FAILED fetch(es) failed" >&2; exit 1
fi
echo "all repos fetched under $ROOT"
