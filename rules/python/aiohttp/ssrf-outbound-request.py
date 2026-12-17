import ipaddress
import urllib.request
from urllib.parse import urlparse

import aiohttp
import requests
from aiohttp import web

ALLOWED_HOSTS = {"api.partner.example.com"}


async def fetch_session_get(request):
    url = request.query["url"]
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.aiohttp.ssrf-outbound-request
        async with session.get(url) as resp:
            return web.Response(text=await resp.text())


async def fetch_match_info(request):
    target = request.match_info["target"]
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.aiohttp.ssrf-outbound-request
        async with session.post(target, data=b"x") as resp:
            return web.Response(text=await resp.text())


async def fetch_request_method(request):
    body = await request.json()
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.aiohttp.ssrf-outbound-request
        async with session.request("GET", body["callback"]) as resp:
            return web.Response(text=await resp.text())


async def fetch_ws(request):
    target = request.query.get("ws")
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.aiohttp.ssrf-outbound-request
        return await session.ws_connect(target)


async def fetch_with_requests(request):
    url = request.query.get("url")
    # ruleid: vygl.python.aiohttp.ssrf-outbound-request
    return web.Response(text=requests.get(url).text)


async def fetch_with_urllib(request):
    url = request.match_info.get("url")
    # ruleid: vygl.python.aiohttp.ssrf-outbound-request
    return web.Response(body=urllib.request.urlopen(url).read())


async def safe_fetch(request):
    url = request.query["url"]
    host = urlparse(url).hostname
    if host not in ALLOWED_HOSTS:
        return web.Response(status=400)
    safe_url = "https://api.partner.example.com/data"
    async with aiohttp.ClientSession() as session:
        # ok: vygl.python.aiohttp.ssrf-outbound-request
        async with session.get(safe_url) as resp:
            return web.Response(text=await resp.text())


async def search_fixed_endpoint(request):
    # The destination comes from configuration; the request value is only a
    # query-string parameter of that fixed endpoint.
    term = request.query["q"]
    async with aiohttp.ClientSession() as session:
        # ok: vygl.python.aiohttp.ssrf-outbound-request
        async with session.get(request.app["search_endpoint"], params={"q": term}) as resp:
            return web.Response(text=await resp.text())
