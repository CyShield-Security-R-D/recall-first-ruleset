# Semantic tests for vygl.python.fastapi.ssrf-outbound-request (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
from urllib.parse import quote, urlparse

import httpx
import requests
from fastapi import APIRouter, Depends, FastAPI
from pydantic import BaseModel

app = FastAPI()
router = APIRouter()
ALLOWED_HOSTS = {"api.partner.example.com"}


class Settings(BaseModel):
    webhook_url: str = "https://hooks.internal.example.com/notify"


def get_settings() -> Settings:
    return Settings()


class Subscription(BaseModel):
    callback: str


@router.get("/router-fetch")
async def router_fetch(url: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return requests.get(url).text


@app.get("/host")
async def by_host(host: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return httpx.get("https://" + host + "/status").json()


@app.post("/subscribe")
async def subscribe(sub: Subscription):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return requests.post(sub.callback, json={"ok": True}).status_code


@app.get("/prefix-check")
async def prefix_check(url: str):
    if not url.startswith("https://api.partner.example.com"):
        return {"error": "denied"}
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return requests.get(url).text


@app.get("/allowlisted")
async def allowlisted(url: str):
    if urlparse(url).hostname in ALLOWED_HOSTS:
        # ok: vygl.python.fastapi.ssrf-outbound-request
        return requests.get(url).text
    return {"error": "denied"}


@app.get("/sync")
def sync_handler(url: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return requests.get(url).text


@app.get("/fixed-origin/{user_id}")
async def fixed_origin(user_id: str):
    # todook: vygl.python.fastapi.ssrf-outbound-request
    return httpx.get("https://api.partner.example.com/users/" + quote(user_id, safe="")).json()


@app.get("/notify")
async def notify(settings: Settings = Depends(get_settings)):
    # todook: vygl.python.fastapi.ssrf-outbound-request
    return requests.post(settings.webhook_url, json={}).status_code


def fetch_remote(target):
    # ruleid(opengrep): vygl.python.fastapi.ssrf-outbound-request
    # ok(semgrep): vygl.python.fastapi.ssrf-outbound-request
    return requests.get(target, timeout=5).text


@app.get("/delegated")
async def delegated(url: str):
    return fetch_remote(url)


@app.get("/constant")
async def constant():
    # ok: vygl.python.fastapi.ssrf-outbound-request
    return requests.get("https://api.partner.example.com/health").text


@app.get("/unrelated")
async def unrelated(name: str):
    # ok: vygl.python.fastapi.ssrf-outbound-request
    return {"hello": name}
