import io
import pickle

try:
    import cPickle
except ImportError:
    cPickle = pickle


def load_bytes(blob):
    # ruleid: vygl.python.pyyaml.pickle-loads-any
    return pickle.loads(blob)


def load_file(path):
    with open(path, "rb") as f:
        # ruleid: vygl.python.pyyaml.pickle-loads-any
        return pickle.load(f)


def load_cpickle(blob):
    # ruleid: vygl.python.pyyaml.pickle-loads-any
    return cPickle.loads(blob)


def load_unpickler(blob):
    # ruleid: vygl.python.pyyaml.pickle-loads-any
    return pickle.Unpickler(io.BytesIO(blob)).load()


def dump_only(obj):
    # ok: vygl.python.pyyaml.pickle-loads-any
    return pickle.dumps(obj)


def use_json(blob):
    import json
    # ok: vygl.python.pyyaml.pickle-loads-any
    return json.loads(blob)
