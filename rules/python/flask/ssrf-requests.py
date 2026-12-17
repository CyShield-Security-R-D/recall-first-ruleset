# Request-shaped accessors in code that has not imported Flask are not Flask input.
@app.route("/fetch")
def fetch_before_import():
    url = request.args.get("url")
    # ok: vygl.python.flask.ssrf-requests
    resp = requests.get(url, timeout=5)
    return resp.text


import urllib.request
import urllib3

import feedparser
import httpx
import requests
import treq
from flask import Flask, request

app = Flask(__name__)
ALLOWED_HOSTS = {"api.internal.example.com"}


@app.route("/fetch")
def fetch():
    url = request.args.get("url")
    # ruleid: vygl.python.flask.ssrf-requests
    resp = requests.get(url, timeout=5)
    return resp.text


@app.route("/proxy")
def proxy():
    target = request.form.get("target")
    # ruleid: vygl.python.flask.ssrf-requests
    return requests.post(target, json={}).text


@app.route("/put")
def put():
    url = request.get_json()["url"]
    # ruleid: vygl.python.flask.ssrf-requests
    return requests.put(url, json={}).text


@app.route("/session")
def session_fetch():
    url = request.headers.get("X-Target")
    s = requests.Session()
    # ruleid: vygl.python.flask.ssrf-requests
    return s.get(url).text


@app.route("/urlopen")
def open_url():
    url = request.args.get("u")
    # ruleid: vygl.python.flask.ssrf-requests
    return urllib.request.urlopen(url).read()


@app.route("/httpx-client")
def httpx_client():
    url = request.args.get("u")
    client = httpx.Client()
    # ruleid: vygl.python.flask.ssrf-requests
    return client.get(url).text


@app.route("/httpx-stream")
def httpx_stream():
    url = request.args.get("u")
    # ruleid: vygl.python.flask.ssrf-requests
    return httpx.stream("GET", url)


@app.route("/urllib3-module")
def urllib3_module():
    url = request.args.get("u")
    # ruleid: vygl.python.flask.ssrf-requests
    return urllib3.request("GET", url).data


@app.route("/treq-fetch")
def treq_fetch():
    url = request.args.get("u")
    # ruleid: vygl.python.flask.ssrf-requests
    return treq.get(url)


@app.route("/feed")
def feed():
    url = request.args.get("u")
    # ruleid: vygl.python.flask.ssrf-requests
    return feedparser.parse(url)


@app.route("/safe-fetch")
def safe_fetch():
    # ok: vygl.python.flask.ssrf-requests
    resp = requests.get("https://api.internal.example.com/status", timeout=5)
    return resp.text


# URL captures arrive as view-function parameters.
@app.route("/by-name/<name>/detail")
def by_captured_name(name):
    # ruleid: vygl.python.flask.ssrf-requests
    return requests.get(name, timeout=5).text


@app.route("/by-id/<int:item_id>")
def by_integer_capture(item_id):
    # An int converter only admits digits.
    # ok: vygl.python.flask.ssrf-requests
    return requests.get(str(item_id), timeout=5).text


def plain_helper(name):
    # Not a route handler: the parameter is not a URL capture.
    # ok: vygl.python.flask.ssrf-requests
    return requests.get(name, timeout=5).text
