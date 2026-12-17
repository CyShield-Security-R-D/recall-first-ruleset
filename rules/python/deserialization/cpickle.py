#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/pickle_deserialize.py
# hash:  8eee173

import cPickle
import StringIO

# cPickle
# ruleid: vygl.python.deserialization.cpickle
serialized = cPickle.dumps({(): []})
# ruleid: vygl.python.deserialization.cpickle
print(cPickle.loads(serialized))

file_obj = StringIO.StringIO()
# ruleid: vygl.python.deserialization.cpickle
cPickle.dump((1,), file_obj)
file_obj.seek(0)
# ruleid: vygl.python.deserialization.cpickle
print(cPickle.load(file_obj))

file_obj.seek(0)
# ruleid: vygl.python.deserialization.cpickle
print(cPickle.Unpickler(file_obj).load())

