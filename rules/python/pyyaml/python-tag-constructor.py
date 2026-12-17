import yaml


def construct_object(loader, node):
    return loader.construct_mapping(node)


def register_object_tag():
    # ruleid: vygl.python.pyyaml.python-tag-constructor
    yaml.add_constructor("tag:yaml.org,2002:python/object:app.Model", construct_object)


def register_multi():
    # ruleid: vygl.python.pyyaml.python-tag-constructor
    yaml.add_multi_constructor("tag:yaml.org,2002:python/object/apply:", construct_object)


def register_object_on_loader():
    # ruleid: vygl.python.pyyaml.python-tag-constructor
    yaml.add_constructor("tag:yaml.org,2002:python/object/new:os.system", construct_object, Loader=yaml.FullLoader)


def register_app_tag():
    # ok: vygl.python.pyyaml.python-tag-constructor
    yaml.add_constructor("!point", construct_object, Loader=yaml.SafeLoader)
