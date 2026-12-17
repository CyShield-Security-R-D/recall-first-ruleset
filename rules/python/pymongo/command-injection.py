import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — user data drives a raw database command
# ---------------------------------------------------------------------------

@app.route("/admin")
def admin():
    cmd = request.get_json()
    # ruleid: vygl.python.pymongo.command-injection
    return db.command(cmd)


@app.route("/stats")
def stats():
    coll = request.args.get("collection")
    # ruleid: vygl.python.pymongo.command-injection
    return db.command({"collStats": coll})


@app.route("/count")
def count():
    coll = request.args.get("collection")
    # ruleid: vygl.python.pymongo.command-injection
    return db.command("count", coll)


# ---------------------------------------------------------------------------
# SAFE — fixed command, coerced argument
# ---------------------------------------------------------------------------

@app.route("/ping")
def ping():
    # ok: vygl.python.pymongo.command-injection
    return db.command("ping")
