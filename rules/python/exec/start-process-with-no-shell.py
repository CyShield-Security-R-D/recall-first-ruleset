# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/os-spawn.py
# hash:  8eee173

import os

# ruleid: vygl.python.exec.start-process-with-no-shell
os.spawnl(mode, path)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.spawnle(mode, path, env)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.spawnlp(mode, file)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.spawnlpe(mode, file, env)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.spawnv(mode, path, args)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.spawnve(mode, path, args, env)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.spawnvp(mode, file, args)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.spawnvpe(mode, file, args, env)

# ruleid: vygl.python.exec.start-process-with-no-shell
os.execl(path, arg0, arg1)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.execle(path, arg0, arg1, env)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.execlp(file, arg0, arg1)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.execlpe(file, arg0, arg1, env)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.execv(path, args)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.execve(path, args, env)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.execvp(file, args)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.execvpe(file, args, env)
# ruleid: vygl.python.exec.start-process-with-no-shell
os.startfile(file, args, env)
