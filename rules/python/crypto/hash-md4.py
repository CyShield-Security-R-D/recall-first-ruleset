#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/crypto-md5.py
# hash:  8eee173

from Crypto.Hash import MD4 as pycrypto_md4
from Cryptodome.Hash import MD4 as pycryptodomex_md4

# ruleid: vygl.python.crypto.hash-md4
pycrypto_md4.new()

# ruleid: vygl.python.crypto.hash-md4
pycryptodomex_md4.new()
