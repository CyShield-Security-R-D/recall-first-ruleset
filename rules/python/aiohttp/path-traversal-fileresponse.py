import pathlib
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


async def guarded_realpath_prefix(request):
    name = request.match_info["name"]
    # Canonicalise, test against the base directory, leave on failure: the path
    # that reaches the sink is confined to the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(full)


async def guarded_resolved_parents(request):
    name = request.match_info["name"]
    base = pathlib.Path("/srv/files")
    target = base / name
    if base not in target.resolve().parents:
        raise ValueError("outside the base directory")
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(target)


async def guarded_is_relative_to(request):
    name = request.match_info["name"]
    base = pathlib.Path("/srv/files")
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        return None
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(target)


async def guarded_resolved_parent_equals(request):
    name = request.match_info["name"]
    base = pathlib.Path("/srv/files")
    target = base / name
    if target.resolve().parent != base.resolve():
        raise ValueError("outside the base directory")
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(target)


async def raw_prefix_is_not_containment(request):
    name = request.match_info["name"]
    # A prefix test on the raw, un-normalised string does not confine the path
    # ("reports/../../etc/passwd" passes it).
    base = "/srv/files"
    full = os.path.join(base, name)
    if not name.startswith("reports"):
        raise ValueError("unexpected name")
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(full)


async def check_without_exit_is_not_a_guard(request):
    name = request.match_info["name"]
    base = "/srv/files"
    full = os.path.join(base, name)
    if not os.path.realpath(full).startswith(base):
        print("path escapes the base directory")
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(full)


async def lexical_is_relative_to_is_not_a_guard(request):
    name = request.match_info["name"]
    base = pathlib.Path("/srv/files")
    # is_relative_to is lexical: without resolve(), "x/../../etc" still passes.
    target = base / name
    if not target.is_relative_to(base):
        return None
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(target)


async def deny_list_is_not_containment(request):
    name = request.match_info["name"]
    # A test that rejects one directory (deny-list) leaves every other location
    # reachable: it is not a containment check.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + "/private"):
        raise ValueError("private area")
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(full)


async def guarded_positive_branch(request):
    name = request.match_info["name"]
    # The sink sits inside the branch taken only when the canonical path is
    # under the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + os.sep):
        # ok: vygl.python.aiohttp.path-traversal-fileresponse
        return web.FileResponse(full)
    raise ValueError("outside the base directory")


async def guarded_realpath_prefix_weakened(request):
    name = request.match_info["name"]
    # Containment test weakened by a second condition: unless STRICT_PATHS is set the
    # traversing path goes through.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep) and os.environ.get("STRICT_PATHS"):
        raise ValueError("outside the base directory")
    # ruleid: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(full)


async def guarded_realpath_prefix_or_empty(request):
    name = request.match_info["name"]
    # A disjunction keeps the guarantee: every path that fails the test still leaves.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not name or not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.aiohttp.path-traversal-fileresponse
    return web.FileResponse(full)
