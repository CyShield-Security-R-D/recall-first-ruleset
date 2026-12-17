import yaml

CONFIG = "/etc/app/config.yaml"


def load_default(data):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return yaml.load(data)


def load_explicit_loader(data):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return yaml.load(data, Loader=yaml.Loader)


def load_full_loader(data):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return yaml.load(data, Loader=yaml.FullLoader)


def load_unsafe_loader(data):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return yaml.load(data, Loader=yaml.UnsafeLoader)


def load_cloader(data):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return yaml.load(data, Loader=yaml.CLoader)


def load_all_default(stream):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return list(yaml.load_all(stream))


def unsafe_load(data):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return yaml.unsafe_load(data)


def unsafe_load_all(stream):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return list(yaml.unsafe_load_all(stream))


def full_load(data):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return yaml.full_load(data)


def full_load_all(stream):
    # ruleid: vygl.python.pyyaml.unsafe-load-any
    return list(yaml.full_load_all(stream))


def load_safe(data):
    # ok: vygl.python.pyyaml.unsafe-load-any
    return yaml.safe_load(data)


def load_safe_loader(data):
    # ok: vygl.python.pyyaml.unsafe-load-any
    return yaml.load(data, Loader=yaml.SafeLoader)
