import jsonpickle

import flask
from flask import request

app = flask.Flask(__name__)


@app.route("/decode")
def decode_payload():
    body = request.get_data(as_text=True)
    # ruleid: vygl.python.pyyaml.jsonpickle-decode
    return jsonpickle.decode(body)


@app.route("/loads")
def loads_payload():
    body = request.get_data(as_text=True)
    # ruleid: vygl.python.pyyaml.jsonpickle-decode
    return jsonpickle.loads(body)


def decode_any(text):
    # ruleid: vygl.python.pyyaml.jsonpickle-decode
    return jsonpickle.unpickler.decode(text)


def decode_safe(text):
    # ok: vygl.python.pyyaml.jsonpickle-decode
    return jsonpickle.decode(text, safe=True)


def use_json(text):
    import json
    # ok: vygl.python.pyyaml.jsonpickle-decode
    return json.loads(text)
