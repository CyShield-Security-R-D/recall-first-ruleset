# Semantic tests for vygl.python.flask.ssrf-requests (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
from urllib.parse import quote, urlparse

import httpx
import requests
from flask import Flask, abort, request

app = Flask(__name__)
ALLOWED = {"news.example.org"}


@app.route("/fetch")
def fetch():
    # ruleid: vygl.python.flask.ssrf-requests
    return requests.get(request.args["url"], timeout=5).text


@app.route("/webhook", methods=["POST"])
def webhook():
    target = request.get_json()["callback"]
    # ruleid: vygl.python.flask.ssrf-requests
    return str(httpx.post(target, json={"ok": True}).status_code)


@app.route("/host")
def by_host():
    host = request.headers.get("X-Upstream")
    # ruleid: vygl.python.flask.ssrf-requests
    return requests.get(f"http://{host}/status").text


@app.route("/allow")
def allowlisted():
    url = request.args.get("url", "")
    if urlparse(url).hostname not in ALLOWED:
        abort(400)
    # todook: vygl.python.flask.ssrf-requests
    return requests.get(url, allow_redirects=False).text


@app.route("/fixed")
def fixed_origin():
    # todook: vygl.python.flask.ssrf-requests
    return requests.get("https://api.example.org/users/" + quote(request.args["user"], safe="")).text


@app.route("/proxy/<host>")
def route_param_host(host):
    # todoruleid: vygl.python.flask.ssrf-requests
    return requests.get(f"http://{host}/status").text


@app.route("/body")
def tainted_body_fixed_url():
    # todook: vygl.python.flask.ssrf-requests
    return requests.post("https://api.example.org/search", json={"q": request.args["q"]}).text


@app.route("/health")
def health():
    # ok: vygl.python.flask.ssrf-requests
    return requests.get("https://api.example.org/health").text
