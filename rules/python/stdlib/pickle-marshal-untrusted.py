import base64
import json
import marshal
import pickle

import cloudpickle
import dill
import joblib
import jsonpickle
import pandas

import flask
from flask import request

app = flask.Flask(__name__)


@app.route("/load", methods=["POST"])
def load_state():
    blob = request.get_data()
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return pickle.loads(blob)


@app.route("/load-b64", methods=["POST"])
def load_b64():
    raw = base64.b64decode(request.form["state"])
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    obj = pickle.loads(raw)
    return str(obj)


@app.route("/load-cookie")
def load_cookie():
    raw = base64.b64decode(request.cookies.get("session"))
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return pickle.loads(raw)


def handle_socket(sock):
    data = sock.recv(4096)
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return marshal.loads(data)


def django_unpickler(request):
    blob = request.body
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return pickle.Unpickler(blob).load()


async def starlette_unpickle(request):
    blob = await request.body()
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return pickle.loads(blob)


def cache_unpickle(cache, key):
    blob = cache.get(key)
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return pickle.loads(blob)


@app.route("/load-dill", methods=["POST"])
def load_dill():
    blob = request.get_data()
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return dill.loads(blob)


@app.route("/load-cloudpickle", methods=["POST"])
def load_cloudpickle():
    blob = request.get_data()
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return cloudpickle.loads(blob)


@app.route("/load-joblib", methods=["POST"])
def load_joblib():
    blob = request.files["model"].read()
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return joblib.load(blob)


@app.route("/load-pandas", methods=["POST"])
def load_pandas():
    blob = request.get_data()
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return pandas.read_pickle(blob)


@app.route("/load-jsonpickle", methods=["POST"])
def load_jsonpickle():
    blob = request.get_data()
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return jsonpickle.decode(blob)


def queue_unpickle(msg):
    body = msg.body
    # ruleid: vygl.python.stdlib.pickle-marshal-untrusted
    return pickle.loads(body)


@app.route("/safe", methods=["POST"])
def safe_json():
    blob = request.get_data()
    # ok: vygl.python.stdlib.pickle-marshal-untrusted
    return json.loads(blob)


def load_trusted_cache():
    with open("/var/cache/app.pickle", "rb") as fh:
        # ok: vygl.python.stdlib.pickle-marshal-untrusted
        return pickle.load(fh)


def from_plain_dict(mapping, key):
    # `mapping` is an ordinary dict, not a cache client. The old rule sourced
    # `$CACHE.get(...)` on any receiver, flagging every `.get()`; anchored to a
    # cache-object name it does not, so this dict read is not flagged.
    blob = mapping.get(key)
    # ok: vygl.python.stdlib.pickle-marshal-untrusted
    return pickle.loads(blob)
