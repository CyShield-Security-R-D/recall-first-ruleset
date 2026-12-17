import tempfile


def write_scratch(data):
    # ruleid: vygl.python.stdlib.tempfile-mktemp-insecure
    path = tempfile.mktemp(suffix=".tmp")
    with open(path, "w") as fh:
        fh.write(data)
    return path


def safe_mkstemp(data):
    # ok: vygl.python.stdlib.tempfile-mktemp-insecure
    fd, path = tempfile.mkstemp(suffix=".tmp")
    with open(fd, "w") as fh:
        fh.write(data)
    return path


def safe_named_temp(data):
    # ok: vygl.python.stdlib.tempfile-mktemp-insecure
    with tempfile.NamedTemporaryFile(delete=False) as fh:
        fh.write(data.encode())
        return fh.name
