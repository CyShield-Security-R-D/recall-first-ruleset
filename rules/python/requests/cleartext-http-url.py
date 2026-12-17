import httpx
import requests
import urllib.request

HOST = "data.example.com"


def login():
    # ruleid: vygl.python.requests.cleartext-http-url
    return requests.post("http://api.example.com/login", json={"pw": "s3cret"}, timeout=10)


def fetch_http():
    # ruleid: vygl.python.requests.cleartext-http-url
    return requests.get("http://data.example.com/export", timeout=10)


def fetch_fstring():
    # ruleid: vygl.python.requests.cleartext-http-url
    return requests.get(f"http://{HOST}/export", timeout=10)


def fetch_httpx():
    # ruleid: vygl.python.requests.cleartext-http-url
    return httpx.get("http://data.example.com/export", timeout=10)


def fetch_httpx_base_url():
    # ruleid: vygl.python.requests.cleartext-http-url
    return httpx.Client(base_url="http://api.example.com")


def fetch_urllib():
    # ruleid: vygl.python.requests.cleartext-http-url
    return urllib.request.urlopen("http://data.example.com/export")


def fetch_session():
    session = requests.Session()
    # ruleid: vygl.python.requests.cleartext-http-url
    return session.get("http://data.example.com/export", timeout=10)


def fetch_https():
    # ok: vygl.python.requests.cleartext-http-url
    return requests.get("https://api.example.com/export", timeout=10)


def fetch_localhost():
    # ok: vygl.python.requests.cleartext-http-url
    return requests.get("http://localhost:8000/health", timeout=10)


def fetch_loopback():
    # ok: vygl.python.requests.cleartext-http-url
    return requests.get("http://127.0.0.1:8000/health", timeout=10)
