import os

import httpx
import requests


def basic_auth_hardcoded():
    # ruleid: vygl.python.requests.hardcoded-auth-credentials
    return requests.get("https://api.example.com", auth=("admin", "hunter2"), timeout=10)


def httpbasic_hardcoded():
    # ruleid: vygl.python.requests.hardcoded-auth-credentials
    return requests.get(
        "https://api.example.com",
        auth=requests.auth.HTTPBasicAuth("admin", "hunter2"),
        timeout=10,
    )


def bearer_hardcoded():
    # ruleid: vygl.python.requests.hardcoded-auth-credentials
    return requests.get(
        "https://api.example.com",
        headers={"Authorization": "Bearer sk-live-abcdef0123456789"},
        timeout=10,
    )


def httpx_hardcoded():
    # ruleid: vygl.python.requests.hardcoded-auth-credentials
    return httpx.get("https://api.example.com", auth=("admin", "hunter2"), timeout=10)


def auth_from_env():
    user = os.environ["API_USER"]
    pw = os.environ["API_PASS"]
    # ok: vygl.python.requests.hardcoded-auth-credentials
    return requests.get("https://api.example.com", auth=(user, pw), timeout=10)


def bearer_from_env():
    token = os.environ["API_TOKEN"]
    # ok: vygl.python.requests.hardcoded-auth-credentials
    return requests.get(
        "https://api.example.com",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
