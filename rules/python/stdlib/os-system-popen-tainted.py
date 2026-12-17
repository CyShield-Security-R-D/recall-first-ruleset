import os


def remove_file(path):
    # ruleid: vygl.python.stdlib.os-system-popen-tainted
    os.system("rm -rf " + path)


def read_proc(host):
    # ruleid: vygl.python.stdlib.os-system-popen-tainted
    handle = os.popen("nslookup " + host)
    return handle.read()


def fixed_command():
    # ok: vygl.python.stdlib.os-system-popen-tainted
    os.system("uptime")


def use_subprocess(path):
    import subprocess
    # ok: vygl.python.stdlib.os-system-popen-tainted
    subprocess.run(["rm", "-rf", path])
