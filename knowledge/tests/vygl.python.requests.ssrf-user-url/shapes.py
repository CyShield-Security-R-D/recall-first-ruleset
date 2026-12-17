# Semantic tests for vygl.python.requests.ssrf-user-url (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
from urllib.parse import quote, urlparse

import requests
from flask import Flask, request

app = Flask(__name__)
ALLOWED = {"news.example.org"}


@app.route("/fetch")
def fetch():
    # ruleid: vygl.python.requests.ssrf-user-url
    return requests.get(request.args.get("url")).text


@app.route("/form", methods=["POST"])
def form():
    # ruleid: vygl.python.requests.ssrf-user-url
    return requests.post(request.form["endpoint"], data={"a": 1}).text


@app.route("/quoted-host")
def quoted_host():
    host = quote(request.args["host"])
    # todoruleid: vygl.python.requests.ssrf-user-url
    return requests.get("http://" + host + "/status").text


@app.route("/allow")
def allowlisted():
    url = request.args.get("url", "")
    if urlparse(url).hostname in ALLOWED:
        # ok: vygl.python.requests.ssrf-user-url
        return requests.get(url, allow_redirects=False).text
    return "denied", 400


@app.route("/early-return")
def early_return():
    url = request.args.get("url", "")
    if urlparse(url).hostname not in ALLOWED:
        return "denied", 400
    # todook: vygl.python.requests.ssrf-user-url
    return requests.get(url, allow_redirects=False).text


@app.route("/health")
def health():
    # ok: vygl.python.requests.ssrf-user-url
    return requests.get("https://api.example.org/health").text
