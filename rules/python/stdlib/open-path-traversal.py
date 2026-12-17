import bz2
import codecs
import gzip
import io
import lzma
import os
import pathlib
import shutil

import flask
from flask import request, send_file
from werkzeug.utils import secure_filename

app = flask.Flask(__name__)
BASE_DIR = "/var/app/uploads"


@app.route("/download")
def download():
    name = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    with open(name) as fh:
        return fh.read()


@app.route("/read")
def read_doc():
    doc = request.args.get("doc")
    # ruleid: vygl.python.stdlib.open-path-traversal
    fd = os.open(doc, os.O_RDONLY)
    return os.read(fd, 1024)


@app.route("/delete")
def delete_doc():
    target = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    os.remove(target)


@app.route("/rmtree")
def rmtree_doc():
    d = request.args.get("dir")
    # ruleid: vygl.python.stdlib.open-path-traversal
    shutil.rmtree(d)


@app.route("/gzip")
def gzip_open():
    name = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    with gzip.open(name) as fh:
        return fh.read()


@app.route("/bz2")
def bz2_open():
    name = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return bz2.open(name).read()


@app.route("/lzma")
def lzma_open():
    name = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return lzma.open(name).read()


@app.route("/codecs")
def codecs_open():
    name = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return codecs.open(name, encoding="utf-8").read()


@app.route("/makedirs")
def make_dirs():
    d = request.args.get("dir")
    # ruleid: vygl.python.stdlib.open-path-traversal
    os.makedirs(d)


@app.route("/chmod")
def chmod_doc():
    target = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    os.chmod(target, 0o600)


@app.route("/symlink")
def symlink_doc():
    target = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    os.symlink(target, "/tmp/link")


@app.route("/copytree")
def copytree_doc():
    src = request.values.get("src")
    # ruleid: vygl.python.stdlib.open-path-traversal
    shutil.copytree(src, "/tmp/out")


@app.route("/listdir")
def listdir_doc():
    d = request.args.get("dir")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return os.listdir(d)


@app.route("/write")
def write_doc():
    name = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    pathlib.Path(name).write_bytes(b"x")


@app.route("/replace")
def replace_doc():
    name = request.args.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    os.replace("/tmp/in", name)


def django_pathlib(request):
    name = request.GET.get("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return pathlib.Path(name).read_text()


def fastapi_path_param(request):
    name = request.path_params["filename"]
    # ruleid: vygl.python.stdlib.open-path-traversal
    return send_file(name)


def io_open_tainted(request):
    name = request.query_params["file"]
    # ruleid: vygl.python.stdlib.open-path-traversal
    return io.open(name).read()


def tornado_open(self):
    name = self.get_argument("file")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return open(name).read()


def aiohttp_open(request):
    name = request.match_info["file"]
    # ruleid: vygl.python.stdlib.open-path-traversal
    return open(name).read()


@app.route("/safe")
def safe_download():
    name = secure_filename(request.args.get("file"))
    path = os.path.join(BASE_DIR, name)
    # ok: vygl.python.stdlib.open-path-traversal
    with open(path) as fh:
        return fh.read()


@app.route("/safe-const")
def safe_const():
    # ok: vygl.python.stdlib.open-path-traversal
    with open("/etc/app/config.yaml") as fh:
        return fh.read()


@app.route("/guarded_realpath_prefix")
def guarded_realpath_prefix():
    name = request.args.get("file")
    # Canonicalise, test against the base directory, leave on failure: the path
    # that reaches the sink is confined to the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.stdlib.open-path-traversal
    return open(full).read()


@app.route("/guarded_resolved_parents")
def guarded_resolved_parents():
    name = request.args.get("file")
    base = pathlib.Path("/srv/files")
    target = base / name
    if base not in target.resolve().parents:
        raise ValueError("outside the base directory")
    # ok: vygl.python.stdlib.open-path-traversal
    return open(target).read()


@app.route("/guarded_is_relative_to")
def guarded_is_relative_to():
    name = request.args.get("file")
    base = pathlib.Path("/srv/files")
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        return None
    # ok: vygl.python.stdlib.open-path-traversal
    return open(target).read()


@app.route("/guarded_resolved_parent_equals")
def guarded_resolved_parent_equals():
    name = request.args.get("file")
    base = pathlib.Path("/srv/files")
    target = base / name
    if target.resolve().parent != base.resolve():
        raise ValueError("outside the base directory")
    # ok: vygl.python.stdlib.open-path-traversal
    return open(target).read()


@app.route("/raw_prefix_is_not_containment")
def raw_prefix_is_not_containment():
    name = request.args.get("file")
    # A prefix test on the raw, un-normalised string does not confine the path
    # ("reports/../../etc/passwd" passes it).
    base = "/srv/files"
    full = os.path.join(base, name)
    if not name.startswith("reports"):
        raise ValueError("unexpected name")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return open(full).read()


@app.route("/check_without_exit_is_not_a_guard")
def check_without_exit_is_not_a_guard():
    name = request.args.get("file")
    base = "/srv/files"
    full = os.path.join(base, name)
    if not os.path.realpath(full).startswith(base):
        print("path escapes the base directory")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return open(full).read()


@app.route("/lexical_is_relative_to_is_not_a_guard")
def lexical_is_relative_to_is_not_a_guard():
    name = request.args.get("file")
    base = pathlib.Path("/srv/files")
    # is_relative_to is lexical: without resolve(), "x/../../etc" still passes.
    target = base / name
    if not target.is_relative_to(base):
        return None
    # ruleid: vygl.python.stdlib.open-path-traversal
    return open(target).read()


@app.route("/deny_list_is_not_containment")
def deny_list_is_not_containment():
    name = request.args.get("file")
    # A test that rejects one directory (deny-list) leaves every other location
    # reachable: it is not a containment check.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + "/private"):
        raise ValueError("private area")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return open(full).read()


@app.route("/guarded_positive_branch")
def guarded_positive_branch():
    name = request.args.get("file")
    # The sink sits inside the branch taken only when the canonical path is
    # under the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + os.sep):
        # ok: vygl.python.stdlib.open-path-traversal
        return open(full).read()
    raise ValueError("outside the base directory")


@app.route("/guarded_realpath_prefix_weakened")
def guarded_realpath_prefix_weakened():
    name = request.args.get("file")
    # Containment test weakened by a second condition: unless STRICT_PATHS is set the
    # traversing path goes through.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep) and os.environ.get("STRICT_PATHS"):
        raise ValueError("outside the base directory")
    # ruleid: vygl.python.stdlib.open-path-traversal
    return open(full).read()


@app.route("/guarded_realpath_prefix_or_empty")
def guarded_realpath_prefix_or_empty():
    name = request.args.get("file")
    # A disjunction keeps the guarantee: every path that fails the test still leaves.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not name or not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.stdlib.open-path-traversal
    return open(full).read()
