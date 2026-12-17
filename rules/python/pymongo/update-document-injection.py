import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — user data drives the filter and/or the update document
# ---------------------------------------------------------------------------

@app.route("/profile", methods=["POST"])
def update_profile():
    body = request.get_json()
    # ruleid: vygl.python.pymongo.update-document-injection
    db.users.update_one({"_id": "me"}, {"$set": body})
    return "ok"


@app.route("/rename", methods=["POST"])
def rename():
    new_name = request.form.get("name")
    update = {"$set": {"name": new_name}}
    # ruleid: vygl.python.pymongo.update-document-injection
    db.users.update_one({"_id": "me"}, update)
    return "ok"


@app.route("/replace", methods=["POST"])
def replace():
    doc = request.get_json()
    # ruleid: vygl.python.pymongo.update-document-injection
    db.users.replace_one({"_id": "me"}, doc)
    return "ok"


@app.route("/bulk", methods=["POST"])
def bulk():
    filt = request.get_json()
    # ruleid: vygl.python.pymongo.update-document-injection
    db.users.update_many(filt, {"$set": {"flagged": True}})
    return "ok"


# ---------------------------------------------------------------------------
# SAFE — explicit allow-listed, type-coerced update
# ---------------------------------------------------------------------------

@app.route("/safe", methods=["POST"])
def safe():
    name = request.form.get("name")
    # ok: vygl.python.pymongo.update-document-injection
    db.users.update_one({"_id": "me"}, {"$set": {"name": str(name)}})
    return "ok"
