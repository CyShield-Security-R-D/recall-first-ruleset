import os

import httpx
import requests

import flask
from flask import request

app = flask.Flask(__name__)

STATIC_PROXIES = {"https": os.environ.get("EGRESS_PROXY", "https://proxy.internal:3128")}


@app.route("/fetch")
def fetch():
    proxy = request.args.get("proxy")
    # ruleid: vygl.python.requests.user-controlled-proxy
    return requests.get("https://api.example.com", proxies={"https": proxy}, timeout=10).text


@app.route("/fetch-dict")
def fetch_dict():
    user_proxies = request.form.get("proxies")
    # ruleid: vygl.python.requests.user-controlled-proxy
    return requests.post("https://api.example.com", proxies=user_proxies, timeout=10).text


@app.route("/fetch-session-attr")
def fetch_session_attr():
    user_proxies = request.args["proxies"]
    session = requests.Session()
    # ruleid: vygl.python.requests.user-controlled-proxy
    session.proxies = user_proxies
    return session.get("https://api.example.com", timeout=10).text


@app.route("/fetch-httpx-proxy")
def fetch_httpx_proxy():
    proxy = request.query_params.get("proxy")
    # ruleid: vygl.python.requests.user-controlled-proxy
    return httpx.Client(proxy=proxy)


@app.route("/fetch-httpx-mounts")
def fetch_httpx_mounts():
    proxy = request.GET["proxy"]
    # ruleid: vygl.python.requests.user-controlled-proxy
    return httpx.AsyncClient(mounts={"https://": proxy})


@app.route("/fetch-static")
def fetch_static():
    # ok: vygl.python.requests.user-controlled-proxy
    return requests.get("https://api.example.com", proxies=STATIC_PROXIES, timeout=10).text


@app.route("/fetch-via-fixed-proxy")
def fetch_via_fixed_proxy():
    # The proxy map is fixed by the deployment; the request value is the
    # destination (reported by the SSRF rules, not by this one).
    target = request.args.get("url")
    # ok: vygl.python.requests.user-controlled-proxy
    return requests.get(target, proxies=load_egress_proxies(), timeout=10).text
