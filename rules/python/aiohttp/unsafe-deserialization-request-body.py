import json
import pickle

import yaml
from aiohttp import web


async def load_pickle(request):
    data = await request.read()
    # ruleid: vygl.python.aiohttp.unsafe-deserialization-request-body
    obj = pickle.loads(data)
    return web.json_response({"ok": str(obj)})


async def load_yaml(request):
    text = await request.text()
    # ruleid: vygl.python.aiohttp.unsafe-deserialization-request-body
    obj = yaml.load(text)
    return web.json_response({"ok": str(obj)})


async def load_yaml_unsafe(request):
    text = await request.text()
    # ruleid: vygl.python.aiohttp.unsafe-deserialization-request-body
    obj = yaml.unsafe_load(text)
    return web.json_response({"ok": str(obj)})


async def load_post_pickle(request):
    form = await request.post()
    # ruleid: vygl.python.aiohttp.unsafe-deserialization-request-body
    obj = pickle.loads(form["blob"])
    return web.json_response({"ok": str(obj)})


async def load_safe(request):
    text = await request.text()
    # ok: vygl.python.aiohttp.unsafe-deserialization-request-body
    obj = json.loads(text)
    return web.json_response(obj)
