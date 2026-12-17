import pathlib
import os
import shutil
from pathlib import Path

import aiofiles
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse

app = FastAPI()
BASE_DIR = "/srv/files"


@app.get("/download")
async def download(filename: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(os.path.join(BASE_DIR, filename))


@app.get("/raw")
async def raw(filename: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(filename)


@app.get("/read")
async def read(name: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    with open(BASE_DIR + "/" + name) as f:
        return f.read()


@app.get("/read-text/{name}")
async def read_text(name: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return Path(name).read_text()


@app.get("/read-bytes")
async def read_bytes(name: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return Path(BASE_DIR + "/" + name).read_bytes()


@app.delete("/rm")
async def remove(request: Request):
    name = request.query_params["f"]
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    os.remove(os.path.join(BASE_DIR, name))


@app.get("/async-read")
async def async_read(name: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    async with aiofiles.open(name) as f:
        return await f.read()


@app.post("/save")
async def save(request: Request):
    name = request.query_params["f"]
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    shutil.copy("/tmp/upload", name)


@app.get("/gzip")
async def gzip_read(name: str):
    import gzip
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return gzip.open(name).read()


@app.get("/header")
async def header_read(request: Request):
    name = request.headers.get("X-File")
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return Path(name).write_bytes(b"x")


@app.post("/body")
async def body_read(request: Request):
    data = await request.json()
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(data["path"])


@app.get("/safe-download")
async def safe_download(filename: str):
    target = Path(BASE_DIR).joinpath(os.path.basename(filename)).resolve()
    # ok: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(os.path.basename(filename))


@app.get("/guarded_realpath_prefix")
async def guarded_realpath_prefix(name: str):
    # Canonicalise, test against the base directory, leave on failure: the path
    # that reaches the sink is confined to the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(full)


@app.get("/guarded_resolved_parents")
async def guarded_resolved_parents(name: str):
    base = pathlib.Path("/srv/files")
    target = base / name
    if base not in target.resolve().parents:
        raise ValueError("outside the base directory")
    # ok: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(target)


@app.get("/guarded_is_relative_to")
async def guarded_is_relative_to(name: str):
    base = pathlib.Path("/srv/files")
    target = (base / name).resolve()
    if not target.is_relative_to(base):
        return None
    # ok: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(target)


@app.get("/guarded_resolved_parent_equals")
async def guarded_resolved_parent_equals(name: str):
    base = pathlib.Path("/srv/files")
    target = base / name
    if target.resolve().parent != base.resolve():
        raise ValueError("outside the base directory")
    # ok: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(target)


@app.get("/raw_prefix_is_not_containment")
async def raw_prefix_is_not_containment(name: str):
    # A prefix test on the raw, un-normalised string does not confine the path
    # ("reports/../../etc/passwd" passes it).
    base = "/srv/files"
    full = os.path.join(base, name)
    if not name.startswith("reports"):
        raise ValueError("unexpected name")
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(full)


@app.get("/check_without_exit_is_not_a_guard")
async def check_without_exit_is_not_a_guard(name: str):
    base = "/srv/files"
    full = os.path.join(base, name)
    if not os.path.realpath(full).startswith(base):
        print("path escapes the base directory")
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(full)


@app.get("/lexical_is_relative_to_is_not_a_guard")
async def lexical_is_relative_to_is_not_a_guard(name: str):
    base = pathlib.Path("/srv/files")
    # is_relative_to is lexical: without resolve(), "x/../../etc" still passes.
    target = base / name
    if not target.is_relative_to(base):
        return None
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(target)


@app.get("/deny_list_is_not_containment")
async def deny_list_is_not_containment(name: str):
    # A test that rejects one directory (deny-list) leaves every other location
    # reachable: it is not a containment check.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + "/private"):
        raise ValueError("private area")
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(full)


@app.get("/guarded_positive_branch")
async def guarded_positive_branch(name: str):
    # The sink sits inside the branch taken only when the canonical path is
    # under the base directory.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if full.startswith(base + os.sep):
        # ok: vygl.python.fastapi.path-traversal-fileresponse
        return FileResponse(full)
    raise ValueError("outside the base directory")


@app.get("/guarded_realpath_prefix_weakened")
async def guarded_realpath_prefix_weakened(name: str):
    # Containment test weakened by a second condition: unless STRICT_PATHS is set the
    # traversing path goes through.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not full.startswith(base + os.sep) and os.environ.get("STRICT_PATHS"):
        raise ValueError("outside the base directory")
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(full)


@app.get("/guarded_realpath_prefix_or_empty")
async def guarded_realpath_prefix_or_empty(name: str):
    # A disjunction keeps the guarantee: every path that fails the test still leaves.
    base = "/srv/files"
    full = os.path.realpath(os.path.join(base, name))
    if not name or not full.startswith(base + os.sep):
        raise ValueError("outside the base directory")
    # ok: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(full)
