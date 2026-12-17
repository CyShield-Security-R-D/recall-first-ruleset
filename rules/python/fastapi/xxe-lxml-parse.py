import xml.etree.ElementTree as ET
from xml.dom import minidom

import defusedxml.ElementTree
import lxml.etree
from fastapi import FastAPI, Request, UploadFile

app = FastAPI()


@app.post("/upload-xml")
async def upload_xml(request: Request):
    data = await request.body()
    # ruleid: vygl.python.fastapi.xxe-lxml-parse
    root = lxml.etree.fromstring(data)
    return {"tag": root.tag}


@app.post("/parse-et")
async def parse_et(request: Request):
    data = await request.body()
    # ruleid: vygl.python.fastapi.xxe-lxml-parse
    root = ET.fromstring(data)
    return {"tag": root.tag}


@app.post("/parse-dom")
async def parse_dom(request: Request):
    data = await request.body()
    # ruleid: vygl.python.fastapi.xxe-lxml-parse
    doc = minidom.parseString(data)
    return {"name": doc.documentElement.nodeName}


@app.post("/upload-file")
async def upload_file(file: UploadFile):
    # UploadFile route param is tainted via $PARAM; taint propagates through
    # .read(), so this stays caught after removing the bare `await $FILE.read()`.
    data = await file.read()
    # ruleid: vygl.python.fastapi.xxe-lxml-parse
    return lxml.etree.fromstring(data)


async def parse_outbound(http_client):
    # `resp` is an outbound client response, not a request upload, and this is not
    # a route handler — the old bare `await $FILE.read()` source flagged it.
    resp = await http_client.get("https://api.example.com/data.xml")
    body = await resp.read()
    # ok: vygl.python.fastapi.xxe-lxml-parse
    return lxml.etree.fromstring(body)


@app.post("/safe-xml")
async def safe_xml(request: Request):
    data = await request.body()
    # ok: vygl.python.fastapi.xxe-lxml-parse
    root = defusedxml.ElementTree.fromstring(data)
    return {"tag": root.tag}
