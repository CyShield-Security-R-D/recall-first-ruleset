import aiohttp
import httpx
import requests
import treq
import urllib.request
import urllib3
import httplib2

import flask
from flask import request

app = flask.Flask(__name__)

ALLOWED_HOSTS = {"https://api.internal.example.com", "https://cdn.example.com"}


@app.route("/fetch")
def fetch():
    target = request.args.get("url")
    # ruleid: vygl.python.requests.ssrf-user-url
    return requests.get(target, timeout=10).text


@app.route("/proxy-delete")
def proxy_delete():
    dest = request.values["endpoint"]
    # ruleid: vygl.python.requests.ssrf-user-url
    return requests.delete(dest, timeout=10).text


@app.route("/proxy-request")
def proxy_request():
    dest = request.args.get("u")
    # ruleid: vygl.python.requests.ssrf-user-url
    return requests.request("GET", dest, timeout=10).text


@app.route("/proxy-api-request")
def proxy_api_request():
    dest = request.args.get("u")
    # ruleid: vygl.python.requests.ssrf-user-url
    return requests.api.request("GET", dest).text


@app.route("/proxy-session")
def proxy_session():
    dest = request.args.get("target")
    session = requests.Session()
    # ruleid: vygl.python.requests.ssrf-user-url
    return session.get(dest, timeout=10).text


@app.route("/proxy-session-send")
def proxy_session_send():
    dest = request.args.get("target")
    session = requests.Session()
    req = requests.Request("GET", dest).prepare()
    # ruleid: vygl.python.requests.ssrf-user-url
    return session.send(req).text


@app.route("/proxy-httpx")
def proxy_httpx():
    dest = request.get_json()
    # ruleid: vygl.python.requests.ssrf-user-url
    return httpx.put(dest, timeout=10).text


@app.route("/proxy-httpx-stream")
def proxy_httpx_stream():
    dest = request.args.get("u")
    # ruleid: vygl.python.requests.ssrf-user-url
    return httpx.stream("GET", dest)


@app.route("/proxy-httpx-client")
def proxy_httpx_client():
    dest = request.query_params.get("u")
    client = httpx.Client()
    # ruleid: vygl.python.requests.ssrf-user-url
    return client.get(dest).text


@app.route("/proxy-treq")
def proxy_treq():
    dest = request.args.get("u")
    # ruleid: vygl.python.requests.ssrf-user-url
    return treq.get(dest)


@app.route("/proxy-httplib2")
def proxy_httplib2():
    dest = request.args.get("u")
    h = httplib2.Http()
    # ruleid: vygl.python.requests.ssrf-user-url
    return h.request(dest)


@app.route("/proxy-urllib")
def proxy_urllib():
    dest = request.args.get("u")
    # ruleid: vygl.python.requests.ssrf-user-url
    return urllib.request.urlopen(dest).read()


@app.route("/proxy-urllib-request")
def proxy_urllib_request():
    dest = request.data["u"]
    # ruleid: vygl.python.requests.ssrf-user-url
    req = urllib.request.Request(dest)
    # ruleid: vygl.python.requests.ssrf-user-url
    return urllib.request.urlopen(req).read()


@app.route("/proxy-urllib3")
def proxy_urllib3():
    dest = request.GET["u"]
    pool = urllib3.PoolManager()
    # ruleid: vygl.python.requests.ssrf-user-url
    return pool.request("GET", dest).data


@app.route("/proxy-urllib3-module")
def proxy_urllib3_module():
    dest = request.GET["u"]
    # ruleid: vygl.python.requests.ssrf-user-url
    return urllib3.request("GET", dest).data


async def proxy_aiohttp():
    dest = request.args.get("u")
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.requests.ssrf-user-url
        async with session.get(dest) as resp:
            return await resp.text()


async def proxy_aiohttp_ws():
    dest = request.args.get("u")
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.requests.ssrf-user-url
        async with session.ws_connect(dest) as ws:
            return ws


class FetchHandler:
    def get(self):
        dest = self.get_argument("url")
        # ruleid: vygl.python.requests.ssrf-user-url
        return requests.get(dest, timeout=10).text


@app.route("/allowlisted")
def allowlisted():
    dest = request.args.get("url")
    if dest in ALLOWED_HOSTS:
        # ok: vygl.python.requests.ssrf-user-url
        return requests.get(dest, timeout=10).text
    return "rejected"


@app.route("/constant")
def constant():
    # ok: vygl.python.requests.ssrf-user-url
    return requests.get("https://api.example.com/health", timeout=10).text


@app.route("/search-upstream")
def search_upstream():
    # The destination comes from configuration; the request value is only a
    # query-string parameter of that fixed endpoint.
    term = request.args.get("q")
    # ok: vygl.python.requests.ssrf-user-url
    return requests.get(app.config["SEARCH_ENDPOINT"], params={"q": term}, timeout=10).text
