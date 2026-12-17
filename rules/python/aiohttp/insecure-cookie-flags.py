from aiohttp import web


async def login_no_flags(request):
    resp = web.Response(text="ok")
    # ruleid: vygl.python.aiohttp.insecure-cookie-flags
    resp.set_cookie("session", "token-value")
    return resp


async def login_secure_false(request):
    resp = web.Response(text="ok")
    # ruleid: vygl.python.aiohttp.insecure-cookie-flags
    resp.set_cookie("session", "token-value", secure=False, httponly=True)
    return resp


async def login_httponly_false(request):
    resp = web.Response(text="ok")
    # ruleid: vygl.python.aiohttp.insecure-cookie-flags
    resp.set_cookie("session", "token-value", httponly=False, secure=True)
    return resp


async def login_safe(request):
    resp = web.Response(text="ok")
    # ok: vygl.python.aiohttp.insecure-cookie-flags
    resp.set_cookie("session", "token-value", httponly=True, secure=True, samesite="Strict")
    return resp
