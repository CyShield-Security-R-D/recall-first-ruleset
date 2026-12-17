import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — user data becomes the JS body of $function / $accumulator
# ---------------------------------------------------------------------------

@app.route("/fn")
def fn():
    js = request.args.get("body")
    pipeline = [
        # ruleid: vygl.python.pymongo.aggregation-function-js-injection
        {"$addFields": {"x": {"$function": {"body": js, "args": [], "lang": "js"}}}}
    ]
    return list(db.orders.aggregate(pipeline))


@app.route("/acc-init")
def acc_init():
    js = request.form.get("init")
    pipeline = [
        # ruleid: vygl.python.pymongo.aggregation-function-js-injection
        {"$group": {"_id": "$k", "v": {"$accumulator": {"init": js, "accumulate": "function(){}", "lang": "js"}}}}
    ]
    return list(db.orders.aggregate(pipeline))


@app.route("/acc-accumulate")
def acc_accumulate():
    js = request.get_json().get("accumulate")
    pipeline = [
        # ruleid: vygl.python.pymongo.aggregation-function-js-injection
        {"$group": {"_id": "$k", "v": {"$accumulator": {"init": "function(){return 0;}", "accumulate": js, "lang": "js"}}}}
    ]
    return list(db.orders.aggregate(pipeline))


# ---------------------------------------------------------------------------
# SAFE — JS body is a hardcoded constant
# ---------------------------------------------------------------------------

@app.route("/safe")
def safe():
    pipeline = [
        # ok: vygl.python.pymongo.aggregation-function-js-injection
        {"$addFields": {"x": {"$function": {"body": "function(a){return a+1;}", "args": ["$n"], "lang": "js"}}}}
    ]
    return list(db.orders.aggregate(pipeline))
