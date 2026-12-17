import base64
import os
import sys

import flask
import requests
import yaml
from flask import request

app = flask.Flask(__name__)


@app.route("/flask-args")
def flask_args():
    data = request.args.get("doc")
    # ruleid: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.load(data)


@app.route("/flask-body")
def flask_body():
    data = request.get_data()
    # ruleid: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.unsafe_load(data)


@app.route("/flask-form")
def flask_form():
    data = request.form["payload"]
    # ruleid: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.load(data, Loader=yaml.FullLoader)


def from_env():
    data = os.environ["APP_YAML"]
    # ruleid: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.full_load(data)


def from_argv():
    data = sys.argv[1]
    # ruleid: vygl.python.pyyaml.unsafe-load-tainted
    return list(yaml.load_all(data))


def from_socket(sock):
    data = sock.recv(4096)
    # ruleid: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.unsafe_load_all(data)


def from_http():
    data = requests.get("https://example.com/config").text
    # ruleid: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.load(data, Loader=yaml.Loader)


def from_base64(blob):
    data = base64.b64decode(blob)
    # ruleid: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.load(data)


@app.route("/safe")
def safe():
    data = request.args.get("doc")
    # ok: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.safe_load(data)


@app.route("/safe-loader")
def safe_loader():
    data = request.args.get("doc")
    # ok: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.load(data, Loader=yaml.SafeLoader)


def from_pipe(pipe):
    # multiprocessing Pipe .recv() is not a network socket. The old rule sourced
    # `$SOCK.recv(...)` on any receiver; anchored to socket-like names it does
    # not, so this local-IPC read is not flagged.
    data = pipe.recv()
    # ok: vygl.python.pyyaml.unsafe-load-tainted
    return yaml.unsafe_load(data)
