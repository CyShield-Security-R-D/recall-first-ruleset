from flask import Flask, make_response, request

app = Flask(__name__)


@app.route("/login", methods=["POST"])
def login():
    resp = make_response("ok")
    # ruleid: vygl.python.flask.insecure-set-cookie-flags
    resp.set_cookie("session", "abc123")
    return resp


@app.route("/set-insecure")
def set_insecure():
    resp = make_response("ok")
    # ruleid: vygl.python.flask.insecure-set-cookie-flags
    resp.set_cookie("auth", "tok", secure=False, httponly=False)
    return resp


@app.route("/set-samesite-none")
def set_samesite_none():
    resp = make_response("ok")
    # ruleid: vygl.python.flask.insecure-set-cookie-flags
    resp.set_cookie("tracker", "v", secure=True, httponly=True, samesite="None")
    return resp


@app.route("/set-httponly-only")
def set_httponly_only():
    resp = make_response("ok")
    # ruleid: vygl.python.flask.insecure-set-cookie-flags
    resp.set_cookie("data", "v", httponly=True)
    return resp


@app.route("/set-hardened")
def set_hardened():
    resp = make_response("ok")
    # ok: vygl.python.flask.insecure-set-cookie-flags
    resp.set_cookie("session", "abc123", secure=True, httponly=True, samesite="Lax")
    return resp
