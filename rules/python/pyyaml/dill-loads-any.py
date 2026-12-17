import io

import dill


def load_bytes(blob):
    # ruleid: vygl.python.pyyaml.dill-loads-any
    return dill.loads(blob)


def load_file(path):
    with open(path, "rb") as f:
        # ruleid: vygl.python.pyyaml.dill-loads-any
        return dill.load(f)


def load_unpickler(blob):
    # ruleid: vygl.python.pyyaml.dill-loads-any
    return dill.Unpickler(io.BytesIO(blob)).load()


def dump_only(obj):
    # ok: vygl.python.pyyaml.dill-loads-any
    return dill.dumps(obj)
