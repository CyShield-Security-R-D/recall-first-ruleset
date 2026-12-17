import flask
from flask import request

app = flask.Flask(__name__)
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — tainted input flows into map_reduce / inline_map_reduce JS
# ---------------------------------------------------------------------------

@app.route("/map-tainted")
def map_tainted():
    js_map = request.args.get("map_fn")
    js_reduce = "function(k,v){return Array.sum(v);}"
    # ruleid: vygl.python.pymongo.map-reduce-js-injection
    result = db.orders.map_reduce(js_map, js_reduce, "out_col")
    return str(result)


@app.route("/reduce-tainted")
def reduce_tainted():
    js_reduce = request.form.get("reduce_fn")
    js_map = "function(){emit(this.status,1);}"
    # ruleid: vygl.python.pymongo.map-reduce-js-injection
    result = db.orders.map_reduce(js_map, js_reduce, "out_col")
    return str(result)


@app.route("/finalize-tainted")
def finalize_tainted():
    js_fin = request.args.get("finalize_fn")
    js_map = "function(){emit(this.status,1);}"
    js_reduce = "function(k,v){return Array.sum(v);}"
    # ruleid: vygl.python.pymongo.map-reduce-js-injection
    result = db.orders.map_reduce(js_map, js_reduce, "out_col", finalize=js_fin)
    return str(result)


@app.route("/inline-map-tainted")
def inline_map_tainted():
    js_map = request.get_json().get("map_fn")
    js_reduce = "function(k,v){return Array.sum(v);}"
    # ruleid: vygl.python.pymongo.map-reduce-js-injection
    result = db.orders.inline_map_reduce(js_map, js_reduce)
    return str(result)


@app.route("/inline-finalize-tainted")
def inline_finalize_tainted():
    js_fin = request.query_params.get("finalize_fn")
    js_map = "function(){emit(this.status,1);}"
    js_reduce = "function(k,v){return Array.sum(v);}"
    # ruleid: vygl.python.pymongo.map-reduce-js-injection
    result = db.orders.inline_map_reduce(js_map, js_reduce, finalize=js_fin)
    return str(result)


# ---------------------------------------------------------------------------
# SAFE — all JS bodies are hardcoded constants; only filter args come from user
# ---------------------------------------------------------------------------

@app.route("/safe")
def safe():
    # ok: vygl.python.pymongo.map-reduce-js-injection
    js_map = "function(){emit(this.status,1);}"
    # ok: vygl.python.pymongo.map-reduce-js-injection
    js_reduce = "function(k,v){return Array.sum(v);}"
    # ok: vygl.python.pymongo.map-reduce-js-injection
    result = db.orders.map_reduce(js_map, js_reduce, "out_col")
    return str(result)


@app.route("/safe-inline")
def safe_inline():
    # ok: vygl.python.pymongo.map-reduce-js-injection
    result = db.orders.inline_map_reduce(
        "function(){emit(this.item,this.price);}",
        "function(k,v){return Array.sum(v);}",
    )
    return str(result)
