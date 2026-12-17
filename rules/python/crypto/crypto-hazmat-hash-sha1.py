#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/crypto-md5.py
# hash:  8eee173

from cryptography.hazmat.primitives import hashes

# ruleid: vygl.python.crypto.crypto-hazmat-hash-sha1
hashes.SHA1()
