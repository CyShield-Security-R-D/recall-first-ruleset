#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/mktemp.py
# hash:  8eee173

from tempfile import mktemp
import tempfile.mktemp as mt
import tempfile as tmp

foo = 'hi'

# ruleid: vygl.python.tmpdir.mktemp-q
mktemp(foo)
# ruleid: vygl.python.tmpdir.mktemp-q
tempfile.mktemp('foo')
# ruleid: vygl.python.tmpdir.mktemp-q
mt(foo)
# ruleid: vygl.python.tmpdir.mktemp-q
tmp.mktemp(foo)
