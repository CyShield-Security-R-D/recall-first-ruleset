import base64
import marshal

import flask
from flask import request

app = flask.Flask(__name__)


@app.route("/decode")
def decode_payload():
    raw = base64.b64decode(request.args.get("data"))
    # ruleid: vygl.python.pyyaml.marshal-loads-tainted
    return marshal.loads(raw)


@app.route("/body")
def from_body():
    data = request.get_data()
    # ruleid: vygl.python.pyyaml.marshal-loads-tainted
    return marshal.loads(data)


def from_socket(sock):
    data = sock.recv(4096)
    # ruleid: vygl.python.pyyaml.marshal-loads-tainted
    return marshal.loads(data)


def from_trusted_cache():
    with open("/var/cache/app.marshal", "rb") as f:
        # ok: vygl.python.pyyaml.marshal-loads-tainted
        return marshal.load(f)


@app.route("/safe")
def safe():
    import json
    data = request.get_data()
    # ok: vygl.python.pyyaml.marshal-loads-tainted
    return json.loads(data)


def from_pipe(pipe):
    # multiprocessing Pipe .recv() is not a network socket. The old rule sourced
    # `$SOCK.recv(...)` on any receiver; anchored to socket-like names it does
    # not, so this local-IPC read is not flagged.
    data = pipe.recv()
    # ok: vygl.python.pyyaml.marshal-loads-tainted
    return marshal.loads(data)
