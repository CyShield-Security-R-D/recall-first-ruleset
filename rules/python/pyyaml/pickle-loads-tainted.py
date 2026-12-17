import base64
import os
import pickle
import sys

import flask
import requests
from flask import request

app = flask.Flask(__name__)


@app.route("/cookie")
def from_cookie():
    blob = request.cookies.get("session")
    # ruleid: vygl.python.pyyaml.pickle-loads-tainted
    return pickle.loads(blob)


@app.route("/body")
def from_body():
    data = request.get_data()
    # ruleid: vygl.python.pyyaml.pickle-loads-tainted
    return pickle.loads(data)


@app.route("/b64")
def from_b64():
    raw = base64.b64decode(request.args.get("p"))
    # ruleid: vygl.python.pyyaml.pickle-loads-tainted
    return pickle.loads(raw)


def from_socket(sock):
    data = sock.recv(8192)
    # ruleid: vygl.python.pyyaml.pickle-loads-tainted
    return pickle.loads(data)


def from_unpickler(sock):
    data = sock.recv(8192)
    import io
    # ruleid: vygl.python.pyyaml.pickle-loads-tainted
    return pickle.Unpickler(io.BytesIO(data)).load()


def from_http():
    data = requests.get("https://example.com/blob").content
    # ruleid: vygl.python.pyyaml.pickle-loads-tainted
    return pickle.loads(data)


def from_env():
    data = base64.b64decode(os.environ["STATE"])
    # ruleid: vygl.python.pyyaml.pickle-loads-tainted
    return pickle.loads(data)


def from_trusted_file():
    with open("/var/lib/app/cache.pkl", "rb") as f:
        # ok: vygl.python.pyyaml.pickle-loads-tainted
        return pickle.load(f)


@app.route("/json")
def safe_json():
    import json
    data = request.get_data()
    # ok: vygl.python.pyyaml.pickle-loads-tainted
    return json.loads(data)


def from_response_body(resp):
    # `resp.body` is an HTTP response body object, not a queue Message payload.
    # The old rule sourced `$MSG.body` on any receiver; anchored to a
    # message-object name it does not, so this is not flagged.
    data = resp.body
    # ok: vygl.python.pyyaml.pickle-loads-tainted
    return pickle.loads(data)
