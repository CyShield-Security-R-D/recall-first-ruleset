#!/usr/bin/env python
# License: MIT (c) GitLab Inc.

import dill

cube = lambda x: x * x *x
# ruleid: vygl.python.deserialization.dill
pickle_answer = dill.dumps(cube)
print(pickle_answer)

# ok: vygl.python.deserialization.dill
dill.dumps("hard coded")
