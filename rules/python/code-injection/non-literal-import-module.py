import importlib
from importlib import import_module


def load_exporter(fmt):
    # ruleid: vygl.python.code-injection.non-literal-import-module
    module = importlib.import_module("exporters." + fmt)
    return module.Exporter()


def load_driver(settings):
    driver_path = settings["DB_DRIVER"]
    # ruleid: vygl.python.code-injection.non-literal-import-module
    return import_module(driver_path)


def legacy_loader(dotted, pkg):
    # ruleid: vygl.python.code-injection.non-literal-import-module
    return importlib.__import__(dotted, fromlist=[pkg])


def relative_loader(leaf):
    # ruleid: vygl.python.code-injection.non-literal-import-module
    return importlib.import_module(leaf, package="exporters")


def load_builtin_exporters():
    # ok: vygl.python.code-injection.non-literal-import-module
    csv_mod = importlib.import_module("exporters.csv_out")
    # ok: vygl.python.code-injection.non-literal-import-module
    xml_mod = import_module(".xml_out", package="exporters")
    # ok: vygl.python.code-injection.non-literal-import-module
    core = importlib.__import__("exporters")
    return csv_mod, xml_mod, core
