# Semantic tests for vygl.python.fastapi.path-traversal-fileresponse (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import os
from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()
BASE = Path("/srv/app/files").resolve()


class Settings(BaseModel):
    export_file: str = "/srv/app/exports/latest.csv"


def get_settings() -> Settings:
    return Settings()


@app.get("/download/{name}")
async def download(name: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(os.path.join(BASE, name))


@app.get("/read")
def read(path: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    with open(f"{BASE}/{path}") as f:
        return f.read()


@app.get("/text")
async def text(name: str):
    # ruleid: vygl.python.fastapi.path-traversal-fileresponse
    return Path(BASE, name).read_text()


@app.get("/basename")
async def basename(name: str):
    # ok: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(os.path.join(BASE, os.path.basename(name)))


@app.get("/contained")
async def contained(name: str):
    full = (BASE / name).resolve()
    if not full.is_relative_to(BASE):
        raise HTTPException(status_code=404)
    # todook: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(full)


@app.get("/export")
async def export(settings: Settings = Depends(get_settings)):
    # todook: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(settings.export_file)


@app.get("/slash/{name}")
async def slash(name: str):
    # todoruleid: vygl.python.fastapi.path-traversal-fileresponse
    return (BASE / name).read_text()


@app.get("/static")
async def static():
    # ok: vygl.python.fastapi.path-traversal-fileresponse
    return FileResponse(BASE / "index.html")
