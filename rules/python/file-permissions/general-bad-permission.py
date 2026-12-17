#!/usr/bin/env python
# License: MIT (c) GitLab Inc.

import os

# ruleid: vygl.python.file-permissions.general-bad-permission
os.chmod(key_file, 0o777)
# ruleid: vygl.python.file-permissions.general-bad-permission
os.chmod('/etc/hosts', 0o777)
# ruleid: vygl.python.file-permissions.general-bad-permission
os.chmod('/tmp/oh_hai', 0x1ff)
# ruleid: vygl.python.file-permissions.general-bad-permission
os.chmod('/tmp/oh_hai', 0o007)
