from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()


@app.get("/set")
async def set_pref(request: Request):
    theme = request.query_params.get("theme")
    # ruleid: vygl.python.trustbound.starlette-session-write
    request.session["theme"] = theme
    return {"ok": True}


@app.post("/set-json")
async def set_json(request: Request):
    body = await request.json()
    # ruleid: vygl.python.trustbound.starlette-session-write
    request.session["prefs"] = body
    return {"ok": True}


@app.get("/cookie")
async def from_cookie(request: Request):
    tid = request.cookies.get("tid")
    # ruleid: vygl.python.trustbound.starlette-session-write
    request.session.setdefault("tid", tid)
    return {"ok": True}


@app.get("/param")
async def from_param(request: Request, role: str):
    # role is an unvalidated query/path param bound by FastAPI.
    # ruleid: vygl.python.trustbound.starlette-session-write
    request.session["role"] = role
    return {"ok": True}


class Prefs(BaseModel):
    theme: str


@app.post("/validated")
async def validated(request: Request, prefs: Prefs):
    # A Pydantic model validated the input across the boundary — acceptable.
    # ok: vygl.python.trustbound.starlette-session-write
    request.session["last_seen_count"] = 1
    return {"ok": True}
