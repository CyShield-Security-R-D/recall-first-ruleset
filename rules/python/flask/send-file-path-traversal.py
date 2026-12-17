import pathlib
import bz2
import gzip
import os
import shutil
from pathlib import Path

import flask
from flask import Flask, request, send_file, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_DIR = "/var/app/uploads"


@app.route("/download")
def download():
    name = request.args.get("filename")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(UPLOAD_DIR, name))


@app.route("/download2")
def download2():
    name = flask.request.args.get("f")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return flask.send_file(name)


@app.route("/read")
def read_file():
    name = request.view_args["name"]
    path = os.path.join(UPLOAD_DIR, name)
    # ruleid: vygl.python.flask.send-file-path-traversal
    with open(path) as fh:
        return fh.read()


@app.route("/read-text")
def read_text():
    name = request.args.get("f")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return Path(os.path.join(UPLOAD_DIR, name)).read_text()


@app.route("/gzip")
def gzip_read():
    name = request.args.get("f")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return gzip.open(name).read()


@app.route("/bz2")
def bz2_read():
    name = request.values.get("f")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return bz2.open(name).read()


@app.route("/move")
def move_file():
    name = request.form.get("f")
    # ruleid: vygl.python.flask.send-file-path-traversal
    shutil.move(name, "/tmp/out")


@app.route("/delete")
def delete_file():
    name = request.args.get("f")
    # ruleid: vygl.python.flask.send-file-path-traversal
    os.remove(os.path.join(UPLOAD_DIR, name))


@app.route("/cookie")
def cookie_file():
    name = request.cookies.get("last")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return Path(name).read_bytes()


@app.route("/get")
def get_file():
    # send_from_directory is safe (internal safe_join blocks traversal)
    name = flask.request.args.get("f")
    # ok: vygl.python.flask.send-file-path-traversal
    return send_from_directory(UPLOAD_DIR, name)


@app.route("/safe-download")
def safe_download():
    name = request.args.get("filename")
    safe = secure_filename(name)
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(UPLOAD_DIR, safe))


@app.route("/safe-static")
def safe_static():
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(UPLOAD_DIR, "logo.png"))


# URL captures arrive as view-function parameters.
@app.route("/by-name/<name>/detail")
def by_captured_name(name):
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(UPLOAD_DIR, name))


@app.route("/by-id/<int:item_id>")
def by_integer_capture(item_id):
    # An int converter only admits digits.
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(UPLOAD_DIR, str(item_id)))


def plain_helper(name):
    # Not a route handler: the parameter is not a URL capture.
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(UPLOAD_DIR, name))


@app.route("/guarded_realpath_prefix")
def guarded_realpath_prefix():
    name = request.args.get("filename")
    # Canonicalise, test against the base directory, leave on failure: the path
    # that reaches the sink is confined to the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(full)


@app.route("/guarded_resolved_parents")
def guarded_resolved_parents():
    name = request.args.get("filename")
    base = pathlib.Path("/srv/files")
    target = base / name
    if base not in target.resolve().parents:
        raise ValueError("outside the base directory")
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(target)


@app.route("/guarded_is_relative_to")
def guarded_is_relative_to():
    name = request.args.get("filename")
    base = pathlib.Path("/srv/files")
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        return None
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(target)


@app.route("/guarded_resolved_parent_equals")
def guarded_resolved_parent_equals():
    name = request.args.get("filename")
    base = pathlib.Path("/srv/files")
    target = base / name
    if target.resolve().parent != base.resolve():
        raise ValueError("outside the base directory")
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(target)


@app.route("/raw_prefix_is_not_containment")
def raw_prefix_is_not_containment():
    name = request.args.get("filename")
    # A prefix test on the raw, un-normalised string does not confine the path
    # ("reports/../../etc/passwd" passes it).
    base = "/srv/files"
    full = os.path.join(base, name)
    if not name.startswith("reports"):
        raise ValueError("unexpected name")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(full)


@app.route("/check_without_exit_is_not_a_guard")
def check_without_exit_is_not_a_guard():
    name = request.args.get("filename")
    base = "/srv/files"
    full = os.path.join(base, name)
    if not os.path.realpath(full).startswith(base):
        print("path escapes the base directory")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(full)


@app.route("/lexical_is_relative_to_is_not_a_guard")
def lexical_is_relative_to_is_not_a_guard():
    name = request.args.get("filename")
    base = pathlib.Path("/srv/files")
    # is_relative_to is lexical: without resolve(), "x/../../etc" still passes.
    target = base / name
    if not target.is_relative_to(base):
        return None
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(target)


@app.route("/deny_list_is_not_containment")
def deny_list_is_not_containment():
    name = request.args.get("filename")
    # A test that rejects one directory (deny-list) leaves every other location
    # reachable: it is not a containment check.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + "/private"):
        raise ValueError("private area")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(full)


@app.route("/guarded_positive_branch")
def guarded_positive_branch():
    name = request.args.get("filename")
    # The sink sits inside the branch taken only when the canonical path is
    # under the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + os.sep):
        # ok: vygl.python.flask.send-file-path-traversal
        return send_file(full)
    raise ValueError("outside the base directory")


@app.route("/guarded_realpath_prefix_weakened")
def guarded_realpath_prefix_weakened():
    name = request.args.get("filename")
    # Containment test weakened by a second condition: unless STRICT_PATHS is set the
    # traversing path goes through.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep) and os.environ.get("STRICT_PATHS"):
        raise ValueError("outside the base directory")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(full)


@app.route("/guarded_realpath_prefix_or_empty")
def guarded_realpath_prefix_or_empty():
    name = request.args.get("filename")
    # A disjunction keeps the guarantee: every path that fails the test still leaves.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not name or not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(full)
