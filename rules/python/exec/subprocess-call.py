# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/subprocess_shell.py
# hash:  8eee173

import subprocess
from subprocess import Popen as pop

def Popen(*args, **kwargs):
    print('hi')

    def __len__(self):
        return 0

# safe
pop('/bin/gcc --version', shell=True)
Popen('/bin/gcc --version', shell=True)

subprocess.Popen('/bin/gcc --version', shell=True)
# ruleid: vygl.python.exec.subprocess-call
subprocess.Popen(['/bin/gcc', '--version'], shell=False)
# ruleid: vygl.python.exec.subprocess-call
subprocess.Popen(['/bin/gcc', '--version'])

# ruleid: vygl.python.exec.subprocess-call
subprocess.call(["/bin/ls",
                 "-l"
                 ])
subprocess.call('/bin/ls -l', shell=True)

# ruleid: vygl.python.exec.subprocess-call
subprocess.check_call(['/bin/ls', '-l'], shell=False)
subprocess.check_call('/bin/ls -l', shell=True)

# ruleid: vygl.python.exec.subprocess-call
subprocess.check_output(['/bin/ls', '-l'])
subprocess.check_output('/bin/ls -l', shell=True)

# ruleid: vygl.python.exec.subprocess-call
subprocess.run(['/bin/ls', '-l'])
subprocess.run('/bin/ls -l', shell=True)

subprocess.Popen('/bin/ls *', shell=True)
subprocess.Popen('/bin/ls %s' % ('something'), shell=True)
subprocess.Popen('/bin/ls {}'.format('something'), shell=True)

command = "/bin/ls" + unknown_function()
subprocess.Popen(command, shell=True)

subprocess.Popen('/bin/ls && cat /etc/passwd', shell=True)

constant_command = 'pwd'
subprocess.call(constant_command, shell=True)
# ruleid: vygl.python.exec.subprocess-call
subprocess.call(constant_command, shell=False)

# unsafe
user_command = input()
# ruleid: vygl.python.exec.subprocess-call
subprocess.run([user_command])
# ruleid: vygl.python.exec.subprocess-call
subprocess.run(user_command)
subprocess.run(user_command, shell=True)
