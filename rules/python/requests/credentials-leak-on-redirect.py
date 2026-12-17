import os

import httpx
import requests
from requests.auth import HTTPBasicAuth

TOKEN = os.environ["TOKEN"]
USER = os.environ["USER"]
PASS = os.environ["PASS"]


def fetch_default_redirects():
    # ruleid: vygl.python.requests.credentials-leak-on-redirect
    return requests.get(
        "https://api.example.com/data",
        headers={"Authorization": f"Bearer {TOKEN}"},
        timeout=10,
    )


def fetch_explicit_redirects():
    # ruleid: vygl.python.requests.credentials-leak-on-redirect
    return requests.get(
        "https://api.example.com/data",
        headers={"Authorization": f"Bearer {TOKEN}"},
        allow_redirects=True,
        timeout=10,
    )


def fetch_lowercase_header():
    # ruleid: vygl.python.requests.credentials-leak-on-redirect
    return requests.get(
        "https://api.example.com/data",
        headers={"authorization": f"Bearer {TOKEN}"},
        timeout=10,
    )


def fetch_session_auth_header():
    session = requests.Session()
    # ruleid: vygl.python.requests.credentials-leak-on-redirect
    return session.get(
        "https://api.example.com/data",
        headers={"Authorization": f"Bearer {TOKEN}"},
        timeout=10,
    )


def fetch_headers_var():
    headers = {"Authorization": f"Bearer {TOKEN}"}
    # ruleid: vygl.python.requests.credentials-leak-on-redirect
    return requests.get("https://api.example.com/data", headers=headers, timeout=10)


def fetch_auth_arg():
    # ruleid: vygl.python.requests.credentials-leak-on-redirect
    return requests.get(
        "https://api.example.com/data",
        auth=HTTPBasicAuth(USER, PASS),
        timeout=10,
    )


def fetch_httpx_auth_header():
    # ruleid: vygl.python.requests.credentials-leak-on-redirect
    return httpx.get(
        "https://api.example.com/data",
        headers={"Authorization": f"Bearer {TOKEN}"},
    )


def fetch_no_redirects():
    # ok: vygl.python.requests.credentials-leak-on-redirect
    return requests.get(
        "https://api.example.com/data",
        headers={"Authorization": f"Bearer {TOKEN}"},
        allow_redirects=False,
        timeout=10,
    )


def fetch_no_auth():
    # ok: vygl.python.requests.credentials-leak-on-redirect
    return requests.get("https://api.example.com/public", timeout=10)
