import socket
import urllib3
from urllib.parse import urlparse

import feedparser
import httpx
import requests
import treq
from fastapi import FastAPI, Request

app = FastAPI()
ALLOWED_HOSTS = {"api.partner.example.com"}


@app.get("/fetch")
async def fetch(url: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return requests.get(url).text


@app.get("/proxy")
async def proxy(target: str):
    async with httpx.AsyncClient() as client:
        # ruleid: vygl.python.fastapi.ssrf-outbound-request
        resp = await client.get(target)
    return resp.text


@app.get("/preview")
async def preview(link: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return httpx.get(link).json()


@app.post("/webhook")
async def webhook(request: Request):
    body = await request.json()
    async with httpx.AsyncClient() as client:
        # ruleid: vygl.python.fastapi.ssrf-outbound-request
        resp = await client.request("GET", body["callback_url"])
    return resp.text


@app.get("/ws")
async def ws(target: str):
    async with httpx.AsyncClient() as client:
        # ruleid: vygl.python.fastapi.ssrf-outbound-request
        return await client.ws_connect(target)


@app.get("/connect")
async def connect(host: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    sock = socket.create_connection((host, 80))
    return {"fd": sock.fileno()}


@app.delete("/del")
async def del_resource(url: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return requests.delete(url).text


@app.get("/pool")
async def pool(url: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return urllib3.request("GET", url).data


@app.get("/treq-fetch")
async def treq_fetch(url: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return treq.get(url)


@app.get("/feed")
async def feed(url: str):
    # ruleid: vygl.python.fastapi.ssrf-outbound-request
    return feedparser.parse(url)


@app.get("/safe-fetch")
async def safe_fetch(url: str):
    host = urlparse(url).hostname
    if host not in ALLOWED_HOSTS:
        return {"error": "host not allowed"}
    safe_url = "https://api.partner.example.com/data"
    # ok: vygl.python.fastapi.ssrf-outbound-request
    return requests.get(safe_url).text


SERVICE_URLS = {"billing": "https://billing.partner.example.com/api"}


@app.get("/allowlisted")
async def allowlisted(url: str):
    if urlparse(url).hostname in ALLOWED_HOSTS:
        # ok: vygl.python.fastapi.ssrf-outbound-request
        return requests.get(url).text
    return {"error": "host not allowed"}


@app.get("/service")
async def service(name: str):
    # ok: vygl.python.fastapi.ssrf-outbound-request
    return httpx.get(SERVICE_URLS[name]).json()
