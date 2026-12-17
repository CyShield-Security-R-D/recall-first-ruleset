from flask import Flask, redirect, request, url_for

app = Flask(__name__)


@app.route("/login")
def login():
    nxt = request.args.get("next")
    # ruleid: vygl.python.flask.open-redirect
    return redirect(nxt)


@app.route("/go")
def go():
    target = request.args.get("url")
    # ruleid: vygl.python.flask.open-redirect
    return redirect(target)


@app.route("/back")
def back():
    ref = request.referrer
    # ruleid: vygl.python.flask.open-redirect
    return redirect(ref)


@app.route("/location")
def location():
    target = request.args.get("url")
    resp = app.make_response("")
    # ruleid: vygl.python.flask.open-redirect
    resp.headers["Location"] = target
    return resp


@app.route("/safe-login")
def safe_login():
    # ok: vygl.python.flask.open-redirect
    return redirect(url_for("dashboard"))


@app.route("/dashboard")
def dashboard():
    return "dashboard"
