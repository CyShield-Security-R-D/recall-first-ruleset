import ast
import json

import bson
import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — parsed request body used as a query/update/pipeline arg
# ---------------------------------------------------------------------------

@app.route("/query")
def query():
    q = json.loads(request.args.get("filter"))
    # ruleid: vygl.python.pymongo.deserialized-filter-injection
    return list(db.users.find(q))


@app.route("/query-literal")
def query_literal():
    q = ast.literal_eval(request.form.get("filter"))
    # ruleid: vygl.python.pymongo.deserialized-filter-injection
    return list(db.users.find(q))


@app.route("/query-bson")
def query_bson():
    q = bson.json_util.loads(request.data)
    # ruleid: vygl.python.pymongo.deserialized-filter-injection
    return list(db.users.find(q))


@app.route("/update")
def update():
    upd = json.loads(request.data)
    # ruleid: vygl.python.pymongo.deserialized-filter-injection
    db.users.update_one({"_id": "me"}, upd)
    return "ok"


# ---------------------------------------------------------------------------
# SAFE — explicit scalar field, no client-controlled document shape
# ---------------------------------------------------------------------------

@app.route("/safe")
def safe():
    name = request.args.get("name")
    # ok: vygl.python.pymongo.deserialized-filter-injection
    return list(db.users.find({"name": str(name)}))


@app.route("/recent")
def recent():
    # The filter is built by the application; the deserialized request value
    # only bounds the result size.
    opts = json.loads(request.args.get("opts"))
    active = build_active_filter()
    # ok: vygl.python.pymongo.deserialized-filter-injection
    return list(db.users.find(active, limit=opts["limit"]))
