import bson
import flask
from flask import request

app = flask.Flask(__name__)
db = None


@app.route("/code")
def make_code():
    body = request.args.get("body")
    # ruleid: vygl.python.pymongo.code-js-eval
    return bson.Code(body)


@app.route("/eval")
def legacy_eval():
    body = request.form.get("body")
    # ruleid: vygl.python.pymongo.code-js-eval
    return db.eval(body)


@app.route("/command-eval")
def command_eval():
    body = request.args.get("body")
    # ruleid: vygl.python.pymongo.code-js-eval
    return db.command({"eval": body})


@app.route("/system-js")
def system_js():
    body = request.args.get("body")
    # ruleid: vygl.python.pymongo.code-js-eval
    db.system_js.compute = body
    return "ok"


@app.route("/safe")
def safe():
    # ok: vygl.python.pymongo.code-js-eval
    return bson.Code("function() { return this.active == true; }")


@app.route("/code-scope")
def code_with_scope():
    # The JavaScript source is chosen by the application; the request value is
    # passed through the scope document, which is data and is never compiled.
    limit = request.args.get("limit")
    source = pick_reducer_source()
    # ok: vygl.python.pymongo.code-js-eval
    return bson.Code(source, scope={"limit": limit})
