import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — user data inside a $expr query operator
# ---------------------------------------------------------------------------

@app.route("/expr")
def expr():
    raw = request.get_json()
    # ruleid: vygl.python.pymongo.expr-operator-injection
    return list(db.orders.find({"$expr": raw}))


@app.route("/expr-gt")
def expr_gt():
    amount = request.args.get("amount")
    # ruleid: vygl.python.pymongo.expr-operator-injection
    return list(db.orders.find({"$expr": {"$gt": ["$total", amount]}}))


# ---------------------------------------------------------------------------
# SAFE — coerced scalar inside a fixed expression
# ---------------------------------------------------------------------------

@app.route("/safe")
def safe():
    amount = request.args.get("amount")
    # ok: vygl.python.pymongo.expr-operator-injection
    return list(db.orders.find({"$expr": {"$gt": ["$total", float(amount)]}}))
