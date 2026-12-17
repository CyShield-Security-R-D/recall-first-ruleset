# License: MIT (c) GitLab Inc.

import subprocess
import os
from subprocess import Popen as pop

# ruleid: vygl.python.exec.os-popen2
os.system("")
# ruleid: vygl.python.exec.os-popen2
os.popen("")
# ruleid: vygl.python.exec.os-popen2
os.popen2("")
# ruleid: vygl.python.exec.os-popen2
os.popen3("")
# ruleid: vygl.python.exec.os-popen2
os.popen4("")
# ruleid: vygl.python.exec.os-popen2
popen2.popen2("")
# ruleid: vygl.python.exec.os-popen2
popen2.popen3("")
# ruleid: vygl.python.exec.os-popen2
popen2.popen4("")
# ruleid: vygl.python.exec.os-popen2
popen2.Popen3("")
# ruleid: vygl.python.exec.os-popen2
popen2.Popen4("")
# ruleid: vygl.python.exec.os-popen2
commands.getoutput("")
# ruleid: vygl.python.exec.os-popen2
commands.getstatusoutput("")

