import base64
import json
import pickle

import yaml
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Blob(BaseModel):
    data: str


@app.post("/restore")
async def restore(blob: Blob):
    raw = base64.b64decode(blob.data)
    # ruleid: vygl.python.fastapi.deserialization-request-body
    return pickle.loads(raw)


@app.post("/config")
async def load_config(body: str):
    # ruleid: vygl.python.fastapi.deserialization-request-body
    return yaml.load(body, Loader=yaml.Loader)


@app.post("/safe-config")
async def safe_config(body: str):
    # ok: vygl.python.fastapi.deserialization-request-body
    return yaml.safe_load(body)


@app.post("/safe-restore")
async def safe_restore(blob: Blob):
    # ok: vygl.python.fastapi.deserialization-request-body
    return json.loads(blob.data)
