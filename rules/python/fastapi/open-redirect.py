from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.responses import RedirectResponse

app = FastAPI()
SAFE_PATHS = {"/dashboard", "/profile"}


@app.get("/login")
async def login(next: str):
    # ruleid: vygl.python.fastapi.open-redirect
    return RedirectResponse(next)


@app.get("/go")
async def go(target: str):
    # ruleid: vygl.python.fastapi.open-redirect
    return RedirectResponse(url=target)


@app.get("/header")
async def header(next: str):
    # ruleid: vygl.python.fastapi.open-redirect
    return Response(status_code=302, headers={"Location": next})


@app.get("/raise")
async def do_raise(request: Request):
    target = request.query_params["url"]
    # ruleid: vygl.python.fastapi.open-redirect
    raise HTTPException(status_code=307, headers={"Location": target})


@app.get("/safe-login")
async def safe_login(next: str):
    dest = next if next in SAFE_PATHS else "/dashboard"
    # ok: vygl.python.fastapi.open-redirect
    return RedirectResponse("/dashboard")
