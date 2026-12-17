from aiohttp import web


async def set_header_assign(request):
    lang = request.query.get("lang")
    resp = web.Response(text="ok")
    # ruleid: vygl.python.aiohttp.header-crlf-injection
    resp.headers["Content-Language"] = lang
    return resp


async def set_header_add(request):
    tag = request.query["tag"]
    resp = web.Response(text="ok")
    # ruleid: vygl.python.aiohttp.header-crlf-injection
    resp.headers.add("X-Tag", tag)
    return resp


async def set_cookie_tainted(request):
    val = request.query.get("v")
    resp = web.Response(text="ok")
    # ruleid: vygl.python.aiohttp.header-crlf-injection
    resp.set_cookie("pref", val)
    return resp


async def set_content_type(request):
    ct = request.headers.get("X-Type")
    # ruleid: vygl.python.aiohttp.header-crlf-injection
    return web.Response(content_type=ct, text="ok")


async def set_header_safe(request):
    lang = request.query.get("lang")
    safe = lang.replace("\r", "").replace("\n", "")
    resp = web.Response(text="ok")
    # ok: vygl.python.aiohttp.header-crlf-injection
    resp.headers["Content-Language"] = safe
    return resp
