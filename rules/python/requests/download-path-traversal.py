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
