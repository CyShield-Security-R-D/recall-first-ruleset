import json
import marshal
import pickle

import yaml
from flask import Flask, request

app = Flask(__name__)


@app.route("/load", methods=["POST"])
def load():
    blob = request.get_data()
    # ruleid: vygl.python.flask.insecure-deserialization
    obj = pickle.loads(blob)
    return str(obj)


@app.route("/config", methods=["POST"])
def config():
    raw = request.form.get("yaml")
    # ruleid: vygl.python.flask.insecure-deserialization
    cfg = yaml.load(raw)
    return str(cfg)


@app.route("/marshal", methods=["POST"])
def load_marshal():
    blob = request.get_data()
    # ruleid: vygl.python.flask.insecure-deserialization
    obj = marshal.loads(blob)
    return str(obj)


@app.route("/fullload", methods=["POST"])
def full_load():
    raw = request.get_json()["doc"]
    # ruleid: vygl.python.flask.insecure-deserialization
    cfg = yaml.full_load(raw)
    return str(cfg)


@app.route("/safe-json", methods=["POST"])
def safe_json():
    raw = request.get_data()
    # ok: vygl.python.flask.insecure-deserialization
    obj = json.loads(raw)
    return str(obj)


@app.route("/safe-yaml", methods=["POST"])
def safe_yaml():
    raw = request.form.get("yaml")
    # ok: vygl.python.flask.insecure-deserialization
    cfg = yaml.safe_load(raw)
    return str(cfg)
