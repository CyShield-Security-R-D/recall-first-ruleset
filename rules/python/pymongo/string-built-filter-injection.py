import json

import bson
import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — user data formatted into a JSON string, parsed, then queried
# ---------------------------------------------------------------------------

@app.route("/by-name")
def by_name():
    name = request.args.get("name")
    raw = '{"name": "%s"}' % name
    # ruleid: vygl.python.pymongo.string-built-filter-injection
    return list(db.users.find(json.loads(raw)))


@app.route("/by-id")
def by_id():
    uid = request.args.get("id")
    raw = '{"_id": "' + uid + '"}'
    # ruleid: vygl.python.pymongo.string-built-filter-injection
    return list(db.users.find(json.loads(raw)))


@app.route("/by-status")
def by_status():
    status = request.form.get("status")
    raw = f'{{"status": "{status}"}}'
    # ruleid: vygl.python.pymongo.string-built-filter-injection
    return db.orders.find_one(json.loads(raw))


@app.route("/by-bson")
def by_bson():
    name = request.args.get("name")
    raw = '{{"name": "{0}"}}'.format(name)
    # ruleid: vygl.python.pymongo.string-built-filter-injection
    return list(db.users.find(bson.json_util.loads(raw)))


# ---------------------------------------------------------------------------
# SAFE — native object with coerced scalar, no string assembly
# ---------------------------------------------------------------------------

@app.route("/safe")
def safe():
    name = request.args.get("name")
    # ok: vygl.python.pymongo.string-built-filter-injection
    return list(db.users.find({"name": str(name)}))


@app.route("/static-filter")
def static_filter():
    # The JSON filter text is chosen by the application; the request value
    # only sets the page offset.
    offset = request.args.get("offset")
    raw = pick_saved_filter_json()
    # ok: vygl.python.pymongo.string-built-filter-injection
    return list(db.users.find(json.loads(raw), skip=offset))
