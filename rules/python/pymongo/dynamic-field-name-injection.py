import flask
from flask import request

app = flask.Flask(__name__)
db = None

ALLOWED = {"name", "email", "status"}


# ---------------------------------------------------------------------------
# TRUE POSITIVES — request value used as a query/update KEY
# ---------------------------------------------------------------------------

@app.route("/search")
def search():
    field = request.args.get("field")
    value = request.args.get("value")
    # ruleid: vygl.python.pymongo.dynamic-field-name-injection
    return list(db.users.find({field: value}))


@app.route("/sort")
def sort():
    field = request.args.get("sort")
    # ruleid: vygl.python.pymongo.dynamic-field-name-injection
    return list(db.users.find({}).sort(field, 1))


@app.route("/set")
def set_field():
    field = request.form.get("field")
    val = request.form.get("value")
    # ruleid: vygl.python.pymongo.dynamic-field-name-injection
    db.users.update_one({"_id": "me"}, {"$set": {field: val}})
    return "ok"


# ---------------------------------------------------------------------------
# SAFE — field name validated against an allow-list
# ---------------------------------------------------------------------------

@app.route("/safe")
def safe():
    field = request.args.get("field")
    if field not in ALLOWED:
        return "bad field", 400
    # ok: vygl.python.pymongo.dynamic-field-name-injection
    return list(db.users.find({"status": "active"}).sort("name", 1))


# ---------------------------------------------------------------------------
# MITIGATED — dynamic field name still used, but only after an allow-list check
# ---------------------------------------------------------------------------

@app.route("/allowlisted")
def allowlisted():
    field = request.args.get("field")
    if field in ALLOWED:
        # ok: vygl.python.pymongo.dynamic-field-name-injection
        return list(db.users.find({field: {"$exists": True}}))
    return "bad field", 400


@app.route("/sort-allowlisted")
def sort_allowlisted():
    field = request.args.get("sort")
    if field in ALLOWED:
        # ok: vygl.python.pymongo.dynamic-field-name-injection
        return list(db.users.find({}).sort(field, 1))
    return "bad field", 400


@app.route("/set-allowlisted")
def set_allowlisted():
    field = request.form.get("field") if request.form.get("field") in ALLOWED else "name"
    # ok: vygl.python.pymongo.dynamic-field-name-injection
    db.users.update_one({"_id": "me"}, {"$set": {field: "x"}})
    return "ok"


@app.route("/by-fixed-field")
def by_fixed_field():
    # The field name is chosen by the application; only the value comes from
    # the request (operator injection in values is reported by another rule).
    value = request.args.get("value")
    field = pick_search_field()
    # ok: vygl.python.pymongo.dynamic-field-name-injection
    return list(db.users.find({field: value}))
