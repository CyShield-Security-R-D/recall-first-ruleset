#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/pycrypto.py
# hash:  8eee173

# ruleid: vygl.python.crypto.import-pycrypto
import Crypto.Cipher
# ruleid: vygl.python.crypto.import-pycrypto
import Crypto.Hash
# ruleid: vygl.python.crypto.import-pycrypto
import Crypto.IO
# ruleid: vygl.python.crypto.import-pycrypto
import Crypto.Protocol
# ruleid: vygl.python.crypto.import-pycrypto
import Crypto.PublicKey
# ruleid: vygl.python.crypto.import-pycrypto
import Crypto.Random
# ruleid: vygl.python.crypto.import-pycrypto
import Crypto.Signature
# ruleid: vygl.python.crypto.import-pycrypto
import Crypto.Util

from . import CryptoMaterialsCacheEntry

def test_pycrypto():
    key = b'Sixteen byte key'
    iv = Random.new().read(AES.block_size)
    cipher = pycrypto_arc2.new(key, AES.MODE_CFB, iv)
    factory = CryptoMaterialsCacheEntry()


def test_pycrypto():
    key = b'Sixteen byte key'
    iv = Random.new().read(AES.block_size)
    cipher = pycrypto_arc2.new(key, AES.MODE_CFB, iv)
    factory = CryptoMaterialsCacheEntry()
