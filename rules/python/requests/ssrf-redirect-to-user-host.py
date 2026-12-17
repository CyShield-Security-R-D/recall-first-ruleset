import requests

import flask
from flask import request

app = flask.Flask(__name__)

ALLOWED = {"api.internal.example.com"}


@app.route("/fetch")
def fetch():
    target = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-redirect-to-user-host
    return requests.get(target, timeout=10).text


@app.route("/fetch-validated-still-redirects")
def fetch_validated():
    target = request.args.get("url")
    from urllib.parse import urlparse

    if urlparse(target).hostname in ALLOWED:
        # ruleid: vygl.python.requests.ssrf-redirect-to-user-host
        return requests.get(target, timeout=10).text
    return "rejected"


@app.route("/fetch-post")
def fetch_post():
    dest = request.form.get("endpoint")
    # ruleid: vygl.python.requests.ssrf-redirect-to-user-host
    return requests.post(dest, json={"a": 1}, timeout=10).text


@app.route("/fetch-no-redirects")
def fetch_no_redirects():
    target = request.args.get("url")
    # ok: vygl.python.requests.ssrf-redirect-to-user-host
    return requests.get(target, allow_redirects=False, timeout=10).text


@app.route("/fetch-literal")
def fetch_literal():
    # ok: vygl.python.requests.ssrf-redirect-to-user-host
    return requests.get("https://api.example.com/health", timeout=10).text


@app.route("/fetch-session")
def fetch_session():
    target_url = request.args.get("url")
    s = requests.Session()
    # ruleid: vygl.python.requests.ssrf-redirect-to-user-host
    return s.get(target_url, timeout=10).text


def rename_field(data, name, selected_exprs, field):
    # ok: vygl.python.requests.ssrf-redirect-to-user-host
    value = data.get(name)
    # ok: vygl.python.requests.ssrf-redirect-to-user-host
    expr = selected_exprs.get(field)
    return value, expr
