#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/crypto-md5.py
# hash:  8eee173

from Crypto.Hash import SHA as pycrypto_sha
from Cryptodome.Hash import SHA as pycryptodomex_sha

# ruleid: vygl.python.crypto.crypto-hash-sha1
pycrypto_sha.new()

# ruleid: vygl.python.crypto.crypto-hash-sha1
pycryptodomex_sha.new()
