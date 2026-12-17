import cloudpickle


def run_task(payload):
    # ruleid: vygl.python.pyyaml.cloudpickle-loads-any
    fn = cloudpickle.loads(payload)
    return fn()


def load_file(path):
    with open(path, "rb") as f:
        # ruleid: vygl.python.pyyaml.cloudpickle-loads-any
        return cloudpickle.load(f)


def serialize_only(fn):
    # ok: vygl.python.pyyaml.cloudpickle-loads-any
    return cloudpickle.dumps(fn)
