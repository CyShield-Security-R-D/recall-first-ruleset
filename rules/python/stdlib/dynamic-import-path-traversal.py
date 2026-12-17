import importlib
import importlib.util
from importlib.machinery import SourceFileLoader

from flask import Flask, request

app = Flask(__name__)

ALLOWED = {"reports": "app.plugins.reports", "export": "app.plugins.export"}


@app.route("/plugin")
def plugin():
    name = request.args.get("mod")
    # ruleid: vygl.python.stdlib.dynamic-import-path-traversal
    return importlib.import_module(name)


@app.route("/dunder")
def dunder():
    name = request.args.get("mod")
    # ruleid: vygl.python.stdlib.dynamic-import-path-traversal
    return __import__(name)


@app.route("/spec")
def spec():
    path = request.args.get("path")
    # ruleid: vygl.python.stdlib.dynamic-import-path-traversal
    return importlib.util.spec_from_file_location("plugin", path)


@app.route("/loader")
def loader():
    path = request.values.get("path")
    # ruleid: vygl.python.stdlib.dynamic-import-path-traversal
    return SourceFileLoader("plugin", path).load_module()


@app.route("/safe")
def safe_plugin():
    # fixed, server-controlled module name
    # ok: vygl.python.stdlib.dynamic-import-path-traversal
    return importlib.import_module("app.plugins.reports")
