import yaml


class IncludeLoader(yaml.Loader):
    """Custom loader that still subclasses the unsafe base."""

    def include(self, node):
        return self.construct_scalar(node)


def load_with_subclass(data):
    # ruleid: vygl.python.pyyaml.custom-loader-subclass
    return yaml.load(data, Loader=IncludeLoader)


class FullSubclass(yaml.FullLoader):
    pass


def load_with_full_subclass(data):
    # ruleid: vygl.python.pyyaml.custom-loader-subclass
    return yaml.load(data, Loader=FullSubclass)


def load_with_alias(data):
    UnsafeAlias = yaml.UnsafeLoader
    # ruleid: vygl.python.pyyaml.custom-loader-subclass
    return yaml.load(data, Loader=UnsafeAlias)


class SafeInclude(yaml.SafeLoader):
    """Subclassing the safe base is the recommended pattern."""

    def include(self, node):
        return self.construct_scalar(node)


def load_with_safe_subclass(data):
    # ok: vygl.python.pyyaml.custom-loader-subclass
    return yaml.load(data, Loader=SafeInclude)
