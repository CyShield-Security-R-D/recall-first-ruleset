#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/random_module.py
# hash:  8eee173

import random
import os
import somelib

# ruleid: vygl.python.random.random
bad = random.random()
# ruleid: vygl.python.random.random
bad = random.randrange()
# ruleid: vygl.python.random.random
bad = random.randint()
# ruleid: vygl.python.random.random
bad = random.choice()
# ruleid: vygl.python.random.random
bad = random.uniform()
# ruleid: vygl.python.random.random
bad = random.triangular()

good = os.urandom()
good = random.SystemRandom()

unknown = random()
unknown = somelib.a.random()
