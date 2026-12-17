import pathlib
import os
import shutil
import urllib.request
from pathlib import Path

import requests
from werkzeug.utils import secure_filename

import flask
from flask import request

app = flask.Flask(__name__)
DOWNLOAD_DIR = "/var/app/downloads"


@app.route("/save")
def save():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # ruleid: vygl.python.requests.download-path-traversal
    with open(name, "wb") as fh:
        fh.write(resp.content)
    return "ok"


@app.route("/retrieve")
def retrieve():
    dest = request.args.get("dest")
    # ruleid: vygl.python.requests.download-path-traversal
    urllib.request.urlretrieve("https://cdn.example.com/asset", dest)
    return "ok"


@app.route("/save-pathlib")
def save_pathlib():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # ruleid: vygl.python.requests.download-path-traversal
    Path(name).write_bytes(resp.content)
    return "ok"


@app.route("/stream")
def stream():
    dest = request.values.get("dest")
    resp = requests.get("https://cdn.example.com/asset", stream=True, timeout=10)
    # ruleid: vygl.python.requests.download-path-traversal
    with open(dest, "wb") as fh:
        shutil.copyfileobj(resp.raw, fh)
    return "ok"


@app.route("/save-safe")
def save_safe():
    name = secure_filename(request.args.get("filename"))
    path = os.path.join(DOWNLOAD_DIR, name)
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # ok: vygl.python.requests.download-path-traversal
    with open(path, "wb") as fh:
        fh.write(resp.content)
    return "ok"


@app.route("/guarded_realpath_prefix")
def guarded_realpath_prefix():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # Canonicalise, test against the base directory, leave on failure: the path
    # that reaches the sink is confined to the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.requests.download-path-traversal
    open(full, "wb").write(resp.content)


@app.route("/guarded_resolved_parents")
def guarded_resolved_parents():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    base = pathlib.Path("/srv/files")
    target = base / name
    if base not in target.resolve().parents:
        raise ValueError("outside the base directory")
    # ok: vygl.python.requests.download-path-traversal
    open(target, "wb").write(resp.content)


@app.route("/guarded_is_relative_to")
def guarded_is_relative_to():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    base = pathlib.Path("/srv/files")
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        return None
    # ok: vygl.python.requests.download-path-traversal
    open(target, "wb").write(resp.content)


@app.route("/guarded_resolved_parent_equals")
def guarded_resolved_parent_equals():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    base = pathlib.Path("/srv/files")
    target = base / name
    if target.resolve().parent != base.resolve():
        raise ValueError("outside the base directory")
    # ok: vygl.python.requests.download-path-traversal
    open(target, "wb").write(resp.content)


@app.route("/raw_prefix_is_not_containment")
def raw_prefix_is_not_containment():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # A prefix test on the raw, un-normalised string does not confine the path
    # ("reports/../../etc/passwd" passes it).
    base = "/srv/files"
    full = os.path.join(base, name)
    if not name.startswith("reports"):
        raise ValueError("unexpected name")
    # ruleid: vygl.python.requests.download-path-traversal
    open(full, "wb").write(resp.content)


@app.route("/check_without_exit_is_not_a_guard")
def check_without_exit_is_not_a_guard():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    base = "/srv/files"
    full = os.path.join(base, name)
    if not os.path.realpath(full).startswith(base):
        print("path escapes the base directory")
    # ruleid: vygl.python.requests.download-path-traversal
    open(full, "wb").write(resp.content)


@app.route("/lexical_is_relative_to_is_not_a_guard")
def lexical_is_relative_to_is_not_a_guard():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    base = pathlib.Path("/srv/files")
    # is_relative_to is lexical: without resolve(), "x/../../etc" still passes.
    target = base / name
    if not target.is_relative_to(base):
        return None
    # ruleid: vygl.python.requests.download-path-traversal
    open(target, "wb").write(resp.content)


@app.route("/deny_list_is_not_containment")
def deny_list_is_not_containment():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # A test that rejects one directory (deny-list) leaves every other location
    # reachable: it is not a containment check.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + "/private"):
        raise ValueError("private area")
    # ruleid: vygl.python.requests.download-path-traversal
    open(full, "wb").write(resp.content)


@app.route("/guarded_positive_branch")
def guarded_positive_branch():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # The sink sits inside the branch taken only when the canonical path is
    # under the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + os.sep):
        # ok: vygl.python.requests.download-path-traversal
        open(full, "wb").write(resp.content)
    raise ValueError("outside the base directory")


@app.route("/guarded_realpath_prefix_weakened")
def guarded_realpath_prefix_weakened():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # Containment test weakened by a second condition: unless STRICT_PATHS is set the
    # traversing path goes through.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep) and os.environ.get("STRICT_PATHS"):
        raise ValueError("outside the base directory")
    # ruleid: vygl.python.requests.download-path-traversal
    open(full, "wb").write(resp.content)


@app.route("/guarded_realpath_prefix_or_empty")
def guarded_realpath_prefix_or_empty():
    name = request.args.get("filename")
    resp = requests.get("https://cdn.example.com/asset", timeout=10)
    # A disjunction keeps the guarantee: every path that fails the test still leaves.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not name or not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.requests.download-path-traversal
    open(full, "wb").write(resp.content)
