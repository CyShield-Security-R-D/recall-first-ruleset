import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — user data drives the aggregation pipeline
# ---------------------------------------------------------------------------

@app.route("/report")
def report():
    pipeline = request.get_json()
    # ruleid: vygl.python.pymongo.aggregate-pipeline-injection
    return list(db.orders.aggregate(pipeline))


@app.route("/group")
def group():
    field = request.args.get("group_by")
    pipeline = [{"$group": {"_id": "$" + field, "n": {"$sum": 1}}}]
    # ruleid: vygl.python.pymongo.aggregate-pipeline-injection
    return list(db.orders.aggregate(pipeline))


@app.route("/match")
def match():
    status = request.args.get("status")
    pipeline = [{"$match": {"status": status}}, {"$count": "n"}]
    # ruleid: vygl.python.pymongo.aggregate-pipeline-injection
    return list(db.orders.aggregate(pipeline))


# ---------------------------------------------------------------------------
# SAFE — fixed pipeline; user value coerced and used only as a scalar
# ---------------------------------------------------------------------------

@app.route("/safe")
def safe():
    status = request.args.get("status")
    pipeline = [{"$match": {"status": str(status)}}, {"$count": "n"}]
    # ok: vygl.python.pymongo.aggregate-pipeline-injection
    return list(db.orders.aggregate(pipeline))


@app.route("/orm-average")
def orm_average():
    # The receiver was filtered with request data, but the argument of this
    # (ORM-style) aggregate call is a constant expression, not a pipeline
    # built from the request.
    rows = Finding.objects.filter(project=request.args.get("project"))
    # ok: vygl.python.pymongo.aggregate-pipeline-injection
    return rows.exclude(score__isnull=True).aggregate(Avg("score"))
