import html

import bleach
from fastapi import FastAPI, Request, Response
from fastapi.responses import HTMLResponse, StreamingResponse
from markupsafe import Markup

app = FastAPI()


@app.get("/hello")
async def hello(name: str):
    # ruleid: vygl.python.fastapi.xss-htmlresponse
    return HTMLResponse(f"<h1>Hello {name}</h1>")


@app.get("/greet")
async def greet(name: str):
    body = "<p>Welcome " + name + "</p>"
    # ruleid: vygl.python.fastapi.xss-htmlresponse
    return HTMLResponse(content=body)


@app.get("/manual")
async def manual(name: str):
    # ruleid: vygl.python.fastapi.xss-htmlresponse
    return Response(f"<p>{name}</p>", media_type="text/html")


@app.get("/markup")
async def markup(request: Request):
    name = request.query_params["name"]
    # ruleid: vygl.python.fastapi.xss-htmlresponse
    return Markup(f"<span>{name}</span>")


@app.get("/sync-hello")
def sync_hello(name: str):
    # ruleid: vygl.python.fastapi.xss-htmlresponse
    return HTMLResponse(f"<h1>Hello {name}</h1>")


@app.get("/header-echo")
async def header_echo(request: Request):
    ua = request.headers.get("user-agent")
    # ruleid: vygl.python.fastapi.xss-htmlresponse
    return HTMLResponse("<p>" + ua + "</p>")


@app.get("/stream")
async def stream(name: str):
    # ruleid: vygl.python.fastapi.xss-htmlresponse
    return StreamingResponse(f"<div>{name}</div>", media_type="text/html")


@app.get("/safe-hello")
async def safe_hello(name: str):
    safe = html.escape(name)
    # ok: vygl.python.fastapi.xss-htmlresponse
    return HTMLResponse(f"<h1>Hello {safe}</h1>")


@app.get("/safe-bleach")
async def safe_bleach(name: str):
    clean = bleach.clean(name)
    # ok: vygl.python.fastapi.xss-htmlresponse
    return HTMLResponse(f"<h1>{clean}</h1>")
