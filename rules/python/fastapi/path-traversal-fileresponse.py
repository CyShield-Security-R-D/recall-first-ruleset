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
