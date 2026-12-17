import os
import tempfile


def write_pidfile(pid):
    # ruleid: vygl.python.stdlib.tempfile-hardcoded-tmp
    with open("/tmp/app.pid", "w") as fh:
        fh.write(str(pid))


def write_cache(data):
    # ruleid: vygl.python.stdlib.tempfile-hardcoded-tmp
    fd = os.open("/var/tmp/cache.dat", os.O_WRONLY | os.O_CREAT)
    os.write(fd, data)


def make_workdir():
    # ruleid: vygl.python.stdlib.tempfile-hardcoded-tmp
    os.mkdir("/tmp/workdir")


def write_shm(data):
    # ruleid: vygl.python.stdlib.tempfile-hardcoded-tmp
    with open("/dev/shm/buffer", "wb") as fh:
        fh.write(data)


def safe_tempfile(data):
    # ok: vygl.python.stdlib.tempfile-hardcoded-tmp
    with tempfile.NamedTemporaryFile(delete=False) as fh:
        fh.write(data)
        return fh.name
