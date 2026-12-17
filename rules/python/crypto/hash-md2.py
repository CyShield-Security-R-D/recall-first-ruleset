#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/crypto-md5.py
# hash:  8eee173

from Crypto.Hash import MD2 as pycrypto_md2
from Cryptodome.Hash import MD2 as pycryptodomex_md2

# ruleid: vygl.python.crypto.hash-md2
pycrypto_md2.new()
# ruleid: vygl.python.crypto.hash-md2
pycryptodomex_md2.new()

