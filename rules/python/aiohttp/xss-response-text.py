import html

import aiohttp_jinja2
from aiohttp import web


async def greet_text(request):
    name = request.query.get("name")
    # ruleid: vygl.python.aiohttp.xss-response-text
    return web.Response(text=f"<h1>Hello {name}</h1>", content_type="text/html")


async def greet_positional(request):
    name = request.query["name"]
    # ruleid: vygl.python.aiohttp.xss-response-text
    return web.Response("<p>" + name + "</p>", content_type="text/html")


async def greet_body(request):
    msg = request.match_info["msg"]
    # ruleid: vygl.python.aiohttp.xss-response-text
    return web.Response(body=f"<div>{msg}</div>".encode(), content_type="text/html")


async def render_tpl(request):
    tpl = await request.text()
    # ruleid: vygl.python.aiohttp.xss-response-text
    return web.Response(
        text=aiohttp_jinja2.render_string(tpl, request, {}), content_type="text/html"
    )


async def greet_body_plain(request):
    msg = request.query.get("msg")
    # ruleid: vygl.python.aiohttp.xss-response-text
    return web.Response(body=("<div>" + msg + "</div>").encode())


async def greet_header(request):
    ref = request.headers.get("Referer")
    # ruleid: vygl.python.aiohttp.xss-response-text
    return web.Response(text="<p>" + ref + "</p>", content_type="text/html")


async def greet_cookie(request):
    last = request.cookies.get("last")
    # ruleid: vygl.python.aiohttp.xss-response-text
    return web.Response(text=f"<span>{last}</span>", content_type="text/html")


async def greet_safe(request):
    name = request.query.get("name")
    safe = html.escape(name)
    # ok: vygl.python.aiohttp.xss-response-text
    return web.Response(text=f"<h1>Hello {safe}</h1>", content_type="text/html")


async def from_orm_row(request):
    # `Model.query.get(pk)` is SQLAlchemy, not the aiohttp request. The old rule
    # sourced `$REQ.query.get(...)` on any receiver, so this database read was a
    # false positive; anchored to a `request`/`req` receiver it is not.
    row = Model.query.get("id")
    # ok: vygl.python.aiohttp.xss-response-text
    return web.Response(text="<p>" + row.title + "</p>", content_type="text/html")
