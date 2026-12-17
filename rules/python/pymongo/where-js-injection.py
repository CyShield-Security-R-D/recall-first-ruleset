import bson
import flask
from bson import Code
from flask import request

app = flask.Flask(__name__)
db = None


@app.route("/search")
def search():
    expr = request.args.get("expr")
    # ruleid: vygl.python.pymongo.where-js-injection
    return list(db.users.find({"$where": expr}))


@app.route("/search-mixed")
def search_mixed():
    expr = request.form.get("expr")
    # ruleid: vygl.python.pymongo.where-js-injection
    return list(db.users.find({"active": True, "$where": expr}))


@app.route("/search-code")
def search_code():
    expr = request.args.get("expr")
    # ruleid: vygl.python.pymongo.where-js-injection
    js = bson.Code(expr)
    # ruleid: vygl.python.pymongo.where-js-injection
    return list(db.users.find({"$where": js}))


@app.route("/safe")
def safe():
    name = request.args.get("name")
    # ok: vygl.python.pymongo.where-js-injection
    return list(db.users.find({"name": str(name)}))
