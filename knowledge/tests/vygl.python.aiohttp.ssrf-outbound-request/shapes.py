# Semantic tests for vygl.python.aiohttp.ssrf-outbound-request (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import ipaddress
from urllib.parse import quote

import aiohttp
from aiohttp import web

ALLOWED = {"news.example.org"}


async def fetch(request):
    url = request.query.get("url")
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.aiohttp.ssrf-outbound-request
        async with session.get(url) as resp:
            return web.Response(text=await resp.text())


async def by_match(request):
    host = request.match_info["host"]
    session = aiohttp.ClientSession()
    # ruleid: vygl.python.aiohttp.ssrf-outbound-request
    resp = await session.get(f"http://{host}/status")
    return web.Response(text=await resp.text())


async def from_json(request):
    body = await request.json()
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.aiohttp.ssrf-outbound-request
        await session.post(body["callback"], json={"ok": True})
    return web.Response(text="ok")


async def ip_parsed(request):
    ip = ipaddress.ip_address(request.query["ip"])
    async with aiohttp.ClientSession() as session:
        # todoruleid: vygl.python.aiohttp.ssrf-outbound-request
        async with session.get(f"http://{ip}/metrics") as resp:
            return web.Response(text=await resp.text())


async def allowlisted(request):
    host = request.query.get("host")
    if host in ALLOWED:
        async with aiohttp.ClientSession() as session:
            # ok: vygl.python.aiohttp.ssrf-outbound-request
            async with session.get(f"https://{host}/feed") as resp:
                return web.Response(text=await resp.text())
    raise web.HTTPBadRequest()


async def encoded_path(request):
    async with aiohttp.ClientSession() as session:
        # ok: vygl.python.aiohttp.ssrf-outbound-request
        async with session.get("https://api.example.org/u/" + quote(request.query["u"], safe="")) as r:
            return web.Response(text=await r.text())


async def health(request):
    async with aiohttp.ClientSession() as session:
        # ok: vygl.python.aiohttp.ssrf-outbound-request
        async with session.get("https://api.example.org/health") as r:
            return web.Response(text=await r.text())
