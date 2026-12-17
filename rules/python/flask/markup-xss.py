import bleach
from flask import Flask, Markup, request

app = Flask(__name__)


@app.route("/profile")
def profile():
    bio = request.args.get("bio")
    # ruleid: vygl.python.flask.markup-xss
    html = Markup("<div>" + bio + "</div>")
    return str(html)


@app.route("/comment")
def comment():
    text = request.form.get("text")
    # ruleid: vygl.python.flask.markup-xss
    return Markup(text)


@app.route("/header-banner")
def header_banner():
    ua = request.headers.get("User-Agent")
    # ruleid: vygl.python.flask.markup-xss
    return Markup("<span>" + ua + "</span>")


@app.route("/cookie")
def cookie():
    val = request.cookies.get("pref")
    # ruleid: vygl.python.flask.markup-xss
    return Markup("<span>" + val + "</span>")


@app.route("/values")
def values():
    v = request.values["q"]
    # ruleid: vygl.python.flask.markup-xss
    return Markup(f"<p>{v}</p>")


@app.route("/list")
def listed():
    tags = request.args.getlist("tag")
    # ruleid: vygl.python.flask.markup-xss
    return Markup("<i>" + tags[0] + "</i>")


@app.route("/json")
def json_src():
    data = request.get_json()
    # ruleid: vygl.python.flask.markup-xss
    return Markup("<p>" + data["x"] + "</p>")


@app.route("/path")
def path_src():
    # ruleid: vygl.python.flask.markup-xss
    return Markup("<p>" + request.path + "</p>")


@app.route("/markupsafe")
def markupsafe_src():
    import markupsafe

    bio = request.args.get("bio")
    # ruleid: vygl.python.flask.markup-xss
    return str(markupsafe.Markup("<div>" + bio + "</div>"))


@app.route("/safe-profile")
def safe_profile():
    bio = request.args.get("bio")
    clean = bleach.clean(bio)
    # ok: vygl.python.flask.markup-xss
    return Markup(clean)


@app.route("/safe-static")
def safe_static():
    # ok: vygl.python.flask.markup-xss
    return Markup("<b>static content</b>")


# URL captures arrive as view-function parameters.
@app.route("/by-name/<name>/detail")
def by_captured_name(name):
    # ruleid: vygl.python.flask.markup-xss
    return Markup("<div>" + name + "</div>")


@app.route("/by-id/<int:item_id>")
def by_integer_capture(item_id):
    # An int converter only admits digits.
    # ok: vygl.python.flask.markup-xss
    return Markup("<div>" + str(item_id) + "</div>")


def plain_helper(name):
    # Not a route handler: the parameter is not a URL capture.
    # ok: vygl.python.flask.markup-xss
    return Markup("<div>" + name + "</div>")
