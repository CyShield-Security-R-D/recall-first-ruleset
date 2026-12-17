import subprocess


def run_user_cmd(user_input):
    cmd = "ls -la " + user_input
    # ruleid: vygl.python.stdlib.subprocess-shell-true
    subprocess.run(cmd, shell=True)


def check_output_dynamic(host):
    # ruleid: vygl.python.stdlib.subprocess-shell-true
    return subprocess.check_output("ping -c1 " + host, shell=True)


def popen_fstring(name):
    # ruleid: vygl.python.stdlib.subprocess-shell-true
    subprocess.Popen(f"echo {name}", shell=True)


def safe_literal_shell():
    # ok: vygl.python.stdlib.subprocess-shell-true
    subprocess.run("ls -la /tmp", shell=True)


def safe_arg_list(user_input):
    # ok: vygl.python.stdlib.subprocess-shell-true
    subprocess.run(["ls", "-la", user_input])
