from aiohttp import web

ALLOWED = {"/dashboard", "/profile"}


async def login_redirect(request):
    nxt = request.query.get("next")
    # ruleid: vygl.python.aiohttp.open-redirect
    raise web.HTTPFound(nxt)


async def redirect_seeother(request):
    url = request.query["url"]
    # ruleid: vygl.python.aiohttp.open-redirect
    raise web.HTTPSeeOther(location=url)


async def redirect_moved(request):
    target = request.match_info["target"]
    # ruleid: vygl.python.aiohttp.open-redirect
    raise web.HTTPMovedPermanently(target)


async def redirect_temp(request):
    data = await request.post()
    # ruleid: vygl.python.aiohttp.open-redirect
    raise web.HTTPTemporaryRedirect(data["return"])


async def redirect_safe(request):
    nxt = request.query.get("next")
    if nxt in ALLOWED:
        # ok: vygl.python.aiohttp.open-redirect
        raise web.HTTPFound(nxt)
    raise web.HTTPFound("/")
