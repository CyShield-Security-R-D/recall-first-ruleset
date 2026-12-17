#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations and test code changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/crypto-md5.py
# hash:  8eee173

import hashlib

# ruleid: vygl.python.crypto.hash-sha1
hashlib.sha1(1)

# Declared non-security use (Python 3.9+): cache keys, ETags, change detection.
# ok: vygl.python.crypto.hash-sha1
etag = hashlib.sha1(b"payload", usedforsecurity=False).hexdigest()

# A collision-resistant digest is not reported by this rule.
# ok: vygl.python.crypto.hash-sha1
strong = hashlib.sha256(b"payload").hexdigest()
