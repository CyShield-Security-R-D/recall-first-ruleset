from flask import Flask, Response, make_response, render_template, request
from markupsafe import escape

app = Flask(__name__)


@app.route("/echo")
def echo():
    msg = request.args.get("msg")
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return make_response("<p>" + msg + "</p>")


@app.route("/banner")
def banner():
    name = request.form.get("name")
    body = "<h1>Hello %s</h1>" % name
    # ruleid: vygl.python.flask.make-response-reflected-xss
    resp = make_response(body, 200)
    return resp


@app.route("/cookie-echo")
def cookie_echo():
    last = request.cookies.get("last")
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return make_response("<p>" + last + "</p>")


@app.route("/html-response")
def html_response():
    q = request.args.get("q")
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return Response("<p>" + q + "</p>", mimetype="text/html")


@app.route("/list-echo")
def list_echo():
    tags = request.args.getlist("tag")
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return make_response("<i>" + tags[0] + "</i>")


@app.route("/raw-response")
def raw_response():
    q = request.args.get("q")
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return Response("<p>" + q + "</p>")


@app.route("/content-type")
def content_type():
    ua = request.headers.get("User-Agent")
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return Response("<span>" + ua + "</span>", content_type="text/html")


@app.route("/values-echo")
def values_echo():
    v = request.values["q"]
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return make_response(f"<p>{v}</p>")


@app.route("/json-source")
def json_source():
    data = request.get_json()
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return make_response("<p>" + data["x"] + "</p>")


@app.route("/path-echo")
def path_echo():
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return make_response("<p>" + request.path + "</p>")


@app.route("/safe-echo")
def safe_echo():
    msg = request.args.get("msg")
    # ok: vygl.python.flask.make-response-reflected-xss
    return make_response("<p>" + str(escape(msg)) + "</p>")


@app.route("/safe-template")
def safe_template():
    msg = request.args.get("msg")
    # ok: vygl.python.flask.make-response-reflected-xss
    return render_template("page.html", msg=msg)


# URL captures arrive as view-function parameters.
@app.route("/by-name/<name>/detail")
def by_captured_name(name):
    # ruleid: vygl.python.flask.make-response-reflected-xss
    return make_response("<p>" + name + "</p>")


@app.route("/by-id/<int:item_id>")
def by_integer_capture(item_id):
    # An int converter only admits digits.
    # ok: vygl.python.flask.make-response-reflected-xss
    return make_response("<p>" + str(item_id) + "</p>")


def plain_helper(name):
    # Not a route handler: the parameter is not a URL capture.
    # ok: vygl.python.flask.make-response-reflected-xss
    return make_response("<p>" + name + "</p>")
