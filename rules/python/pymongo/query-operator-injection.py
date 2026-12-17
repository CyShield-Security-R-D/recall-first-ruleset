import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — raw request values become query filter values
# ---------------------------------------------------------------------------

@app.route("/login")
def login():
    username = request.json.get("username")
    password = request.json.get("password")
    # ruleid: vygl.python.pymongo.query-operator-injection
    return db.users.find_one({"username": username, "password": password})


@app.route("/user")
def user():
    uid = request.args.get("id")
    # ruleid: vygl.python.pymongo.query-operator-injection
    return list(db.users.find({"_id": uid}))


@app.route("/delete")
def delete():
    name = request.form.get("name")
    # ruleid: vygl.python.pymongo.query-operator-injection
    db.users.delete_one({"name": name})
    return "ok"


@app.route("/count")
def count():
    status = request.query_params.get("status")
    # ruleid: vygl.python.pymongo.query-operator-injection
    return db.orders.count_documents({"status": status})


@app.route("/whole-body")
def whole_body():
    body = request.get_json()
    # ruleid: vygl.python.pymongo.query-operator-injection
    return list(db.users.find(body))


# ---------------------------------------------------------------------------
# SAFE — values coerced to scalars before use
# ---------------------------------------------------------------------------

@app.route("/safe-coerce")
def safe_coerce():
    uid = request.args.get("id")
    # ok: vygl.python.pymongo.query-operator-injection
    return list(db.users.find({"_id": str(uid)}))


@app.route("/safe-constant")
def safe_constant():
    # ok: vygl.python.pymongo.query-operator-injection
    return list(db.users.find({"active": True}))
