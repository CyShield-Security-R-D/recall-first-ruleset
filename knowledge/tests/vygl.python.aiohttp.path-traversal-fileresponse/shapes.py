# Semantic tests for vygl.python.aiohttp.path-traversal-fileresponse (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import os
from pathlib import Path

import aiofiles
from aiohttp import web

BASE = Path("/srv/app/files").resolve()


async def download(request):
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(os.path.join(BASE, request.match_info["name"]))


async def read_async(request):
    name = request.query.get("name")
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    async with aiofiles.open(f"{BASE}/{name}") as f:
        return web.Response(text=await f.read())


async def basename(request):
    name = os.path.basename(request.match_info["name"])
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(os.path.join(BASE, name))


async def contained(request):
    full = (BASE / request.match_info["name"]).resolve()
    if not full.is_relative_to(BASE):
        raise web.HTTPNotFound()
    # todook: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(full)


def sync_helper(request):
    # todoruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return open(os.path.join(BASE, request.query["name"])).read()


async def static(request):
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(BASE / "index.html")


app = web.Application()
app.router.add_get("/download/{name}", download)
app.router.add_static("/static/", BASE)
