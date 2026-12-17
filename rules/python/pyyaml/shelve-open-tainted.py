import os
import shelve

import flask
from flask import request

app = flask.Flask(__name__)


@app.route("/profile")
def open_profile():
    name = request.args.get("user")
    # ruleid: vygl.python.pyyaml.shelve-open-tainted
    db = shelve.open(name)
    return dict(db)


@app.route("/cache")
def open_cache():
    key = request.args.get("key")
    # ruleid: vygl.python.pyyaml.shelve-open-tainted
    db = shelve.open("/cache/" + key)
    return dict(db)


def open_from_env():
    path = os.environ["SHELF_PATH"]
    # ruleid: vygl.python.pyyaml.shelve-open-tainted
    return shelve.open(path)


def open_trusted():
    # ok: vygl.python.pyyaml.shelve-open-tainted
    return shelve.open("/var/lib/app/state.db")
