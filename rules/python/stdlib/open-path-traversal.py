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
