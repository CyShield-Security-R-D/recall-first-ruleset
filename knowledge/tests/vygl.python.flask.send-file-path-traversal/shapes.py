# Semantic tests for vygl.python.flask.send-file-path-traversal (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import os
from pathlib import Path

from flask import Flask, abort, request, send_file, send_from_directory
from werkzeug.security import safe_join
from werkzeug.utils import secure_filename

app = Flask(__name__)
BASE = "/srv/app/files"


@app.route("/download")
def download():
    name = request.args.get("name")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(BASE, name))


@app.route("/read")
def read_text():
    name = request.args["name"]
    # ruleid: vygl.python.flask.send-file-path-traversal
    with open(BASE + "/" + name) as f:
        return f.read()


@app.route("/basename")
def basename_only():
    name = os.path.basename(request.args["name"])
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(BASE, name))


@app.route("/stripped")
def dotdot_stripped():
    name = request.args["name"].replace("../", "")
    # ruleid: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(BASE, name))


@app.route("/delete", methods=["POST"])
def delete():
    target = request.form["path"]
    # ruleid: vygl.python.flask.send-file-path-traversal
    os.remove(os.path.join(BASE, target))
    return "ok"


@app.route("/safe-dir")
def safe_dir():
    # ok: vygl.python.flask.send-file-path-traversal
    return send_from_directory(BASE, request.args["name"])


@app.route("/secure")
def secure():
    name = secure_filename(request.args.get("name", ""))
    if not name:
        abort(400)
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(BASE, name))


@app.route("/safe-join")
def with_safe_join():
    path = safe_join(BASE, request.args["name"])
    if path is None:
        abort(404)
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(path)


@app.route("/contained")
def contained():
    path = os.path.realpath(os.path.join(BASE, request.args["name"]))
    if os.path.commonpath([path, BASE]) != BASE:
        abort(404)
    # todook: vygl.python.flask.send-file-path-traversal
    return send_file(path)


@app.route("/files/<path:filename>")
def route_param(filename):
    # todoruleid: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(BASE, filename))


@app.route("/pathlib")
def pathlib_read():
    p = Path(BASE) / request.args["name"]
    # todoruleid: vygl.python.flask.send-file-path-traversal
    return p.read_text()


@app.route("/static-report")
def static_report():
    # ok: vygl.python.flask.send-file-path-traversal
    return send_file(os.path.join(BASE, "report.pdf"))
