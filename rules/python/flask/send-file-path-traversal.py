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
