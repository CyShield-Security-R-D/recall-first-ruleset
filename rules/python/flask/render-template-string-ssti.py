import flask
from flask import Flask, request, render_template, render_template_string

app = Flask(__name__)


@app.route("/hello")
def hello():
    name = request.args.get("name")
    # ruleid: vygl.python.flask.render-template-string-ssti
    return render_template_string("<h1>Hello " + name + "</h1>")


@app.route("/greet")
def greet():
    name = flask.request.form.get("name")
    template = "Welcome %s" % name
    # ruleid: vygl.python.flask.render-template-string-ssti
    return flask.render_template_string(template)


@app.route("/cookie-theme")
def cookie_theme():
    theme = request.cookies.get("theme")
    # ruleid: vygl.python.flask.render-template-string-ssti
    return render_template_string("<body class='" + theme + "'>")


@app.route("/safe-context")
def safe_context():
    name = request.args.get("name")
    # ok: vygl.python.flask.render-template-string-ssti
    return render_template("hello.html", name=name)


@app.route("/safe-constant")
def safe_constant():
    # ok: vygl.python.flask.render-template-string-ssti
    return render_template_string("<h1>Hello world</h1>")


# URL captures arrive as view-function parameters.
@app.route("/by-name/<name>/detail")
def by_captured_name(name):
    # ruleid: vygl.python.flask.render-template-string-ssti
    return render_template_string("<h1>Hello " + name + "</h1>")


@app.route("/by-id/<int:item_id>")
def by_integer_capture(item_id):
    # An int converter only admits digits.
    # ok: vygl.python.flask.render-template-string-ssti
    return render_template_string("<h1>Hello " + str(item_id) + "</h1>")


def plain_helper(name):
    # Not a route handler: the parameter is not a URL capture.
    # ok: vygl.python.flask.render-template-string-ssti
    return render_template_string("<h1>Hello " + name + "</h1>")
