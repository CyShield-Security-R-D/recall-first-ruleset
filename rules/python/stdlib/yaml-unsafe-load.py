import yaml
import ruamel.yaml


def load_config(raw):
    # ruleid: vygl.python.stdlib.yaml-unsafe-load
    return yaml.load(raw)


def load_with_full(raw):
    # ruleid: vygl.python.stdlib.yaml-unsafe-load
    return yaml.load(raw, Loader=yaml.FullLoader)


def load_unsafe(raw):
    # ruleid: vygl.python.stdlib.yaml-unsafe-load
    return yaml.unsafe_load(raw)


def load_full_load(raw):
    # ruleid: vygl.python.stdlib.yaml-unsafe-load
    return yaml.full_load(raw)


def load_unsafe_all(raw):
    # ruleid: vygl.python.stdlib.yaml-unsafe-load
    return yaml.unsafe_load_all(raw)


def load_all_full_loader(raw):
    # ruleid: vygl.python.stdlib.yaml-unsafe-load
    return yaml.load_all(raw, Loader=yaml.UnsafeLoader)


def load_ruamel_unsafe(raw):
    # ruleid: vygl.python.stdlib.yaml-unsafe-load
    return ruamel.yaml.YAML(typ="unsafe").load(raw)


def load_ruamel_instance(raw):
    y = ruamel.yaml.YAML(typ="unsafe")
    # ruleid: vygl.python.stdlib.yaml-unsafe-load
    return y.load(raw)


def load_safe(raw):
    # ok: vygl.python.stdlib.yaml-unsafe-load
    return yaml.safe_load(raw)


def load_safe_loader(raw):
    # ok: vygl.python.stdlib.yaml-unsafe-load
    return yaml.load(raw, Loader=yaml.SafeLoader)


def load_ruamel_safe(raw):
    # ok: vygl.python.stdlib.yaml-unsafe-load
    return ruamel.yaml.YAML(typ="safe").load(raw)
