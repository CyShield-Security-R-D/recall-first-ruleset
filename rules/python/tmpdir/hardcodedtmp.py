# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations and test code changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/hardcoded-tmp.py
# hash:  8eee173
import os
import io
from pathlib import Path

# ruleid: vygl.python.tmpdir.hardcodedtmp
with open('/tmp/abc', 'w') as f:
    f.write('def')

# ruleid: vygl.python.tmpdir.hardcodedtmp
os.open('/tmp/cache', os.O_RDWR)

# ruleid: vygl.python.tmpdir.hardcodedtmp
os.mkdir('/var/tmp/work')

# ruleid: vygl.python.tmpdir.hardcodedtmp
os.makedirs('/tmp/a/b')

# ruleid: vygl.python.tmpdir.hardcodedtmp
io.open('/tmp/data', 'w')

# ruleid: vygl.python.tmpdir.hardcodedtmp
Path('x').open('/tmp/nope', 'w')

# not a creation/open sink — just a string, log, or check
print('/tmp/x')
os.path.exists('/tmp/cache')
log_path = '/tmp/foo'
if name == '/tmp/foo':
    pass

# tmp not at a leading path segment
with open('/abc/tmp', 'w') as g:
    g.write('def')

# unrelated path
with open('/foo/bar', 'w') as h:
    h.write('def')
