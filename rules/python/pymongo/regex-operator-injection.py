import re

import bson
import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — user-controlled $regex pattern
# ---------------------------------------------------------------------------

@app.route("/search")
def search():
    term = request.args.get("q")
    # ruleid: vygl.python.pymongo.regex-operator-injection
    return list(db.products.find({"name": {"$regex": term}}))


@app.route("/search-opt")
def search_opt():
    term = request.args.get("q")
    # ruleid: vygl.python.pymongo.regex-operator-injection
    return list(db.products.find({"name": {"$regex": term, "$options": "i"}}))


@app.route("/search-bson")
def search_bson():
    term = request.form.get("q")
    # ruleid: vygl.python.pymongo.regex-operator-injection
    pat = bson.Regex(term)
    return list(db.products.find({"name": pat}))


# ---------------------------------------------------------------------------
# SAFE — escaped pattern, anchored prefix match
# ---------------------------------------------------------------------------

@app.route("/safe")
def safe():
    term = request.args.get("q")
    # ok: vygl.python.pymongo.regex-operator-injection
    return list(db.products.find({"name": {"$regex": "^" + re.escape(term)}}))
