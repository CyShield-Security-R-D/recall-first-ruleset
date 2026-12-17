import os
from pathlib import Path

import aiofiles
from aiohttp import web

BASE = Path("/var/www/files")


async def download_fileresponse(request):
    name = request.match_info["name"]
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(BASE / name)


async def download_join(request):
    name = request.match_info.get("name")
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(os.path.join("/var/www/files", name))


async def download_open(request):
    fname = request.query.get("file")
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    with open(BASE / fname) as fh:
        return web.Response(text=fh.read())


async def download_aiofiles(request):
    path = request.query["path"]
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    async with aiofiles.open(path) as fh:
        return web.Response(body=await fh.read())


async def download_readtext(request):
    name = request.match_info["name"]
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.Response(text=Path(name).read_text())


async def download_writebytes(request):
    data = await request.post()
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    Path(data["dest"]).write_bytes(b"x")


async def download_header(request):
    name = request.headers.get("X-File")
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(name)


async def remove_handler(request):
    name = request.query["f"]
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    os.remove(BASE / name)


async def download_safe(request):
    name = request.match_info["name"]
    safe = os.path.basename(name)
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(BASE / safe)


async def download_const(request):
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(BASE / "logo.png")
