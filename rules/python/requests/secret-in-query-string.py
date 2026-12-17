import os

import requests

API_KEY = os.environ["API_KEY"]


def fetch_with_key():
    # ruleid: vygl.python.requests.secret-in-query-string
    return requests.get("https://api.example.com/data", params={"api_key": API_KEY}, timeout=10)


def fetch_with_token():
    token = os.environ["TOKEN"]
    # ruleid: vygl.python.requests.secret-in-query-string
    return requests.get(
        "https://api.example.com/data",
        params={"format": "json", "access_token": token},
        timeout=10,
    )


def fetch_with_header():
    # ok: vygl.python.requests.secret-in-query-string
    return requests.get(
        "https://api.example.com/data",
        params={"format": "json", "page": "1"},
        headers={"Authorization": f"Bearer {API_KEY}"},
        timeout=10,
    )
