from flask import Flask, Response, jsonify, request

app = Flask(__name__)


@app.route("/render")
def render():
    data = request.args.get("data")
    # ruleid: vygl.python.flask.jsonify-reflected-input
    return Response("<html>" + data + "</html>", mimetype="text/html")


@app.route("/jsonp")
def jsonp():
    cb = request.args.get("callback")
    # ruleid: vygl.python.flask.jsonify-reflected-input
    return Response(cb + "({})", mimetype="application/javascript")


@app.route("/header-render")
def header_render():
    fmt = request.headers.get("X-Format")
    # ruleid: vygl.python.flask.jsonify-reflected-input
    return Response("<html>" + fmt + "</html>", mimetype="text/html")


@app.route("/jsonp-ct")
def jsonp_ct():
    cb = request.args.get("callback")
    # ruleid: vygl.python.flask.jsonify-reflected-input
    return Response(cb + "({})", content_type="application/javascript")


@app.route("/jsonp-textjs")
def jsonp_textjs():
    cb = request.args["callback"]
    # ruleid: vygl.python.flask.jsonify-reflected-input
    return Response(cb + "({})", mimetype="text/javascript")


@app.route("/safe-json")
def safe_json():
    data = request.args.get("data")
    # ok: vygl.python.flask.jsonify-reflected-input
    return jsonify({"value": data})


@app.route("/safe-response")
def safe_response():
    data = request.args.get("data")
    # ok: vygl.python.flask.jsonify-reflected-input
    return Response(data, mimetype="application/json")


# URL captures arrive as view-function parameters.
@app.route("/by-name/<name>/detail")
def by_captured_name(name):
    # ruleid: vygl.python.flask.jsonify-reflected-input
    return Response("<html>" + name + "</html>", mimetype="text/html")


@app.route("/by-id/<int:item_id>")
def by_integer_capture(item_id):
    # An int converter only admits digits.
    # ok: vygl.python.flask.jsonify-reflected-input
    return Response("<html>" + str(item_id) + "</html>", mimetype="text/html")


def plain_helper(name):
    # Not a route handler: the parameter is not a URL capture.
    # ok: vygl.python.flask.jsonify-reflected-input
    return Response("<html>" + name + "</html>", mimetype="text/html")
