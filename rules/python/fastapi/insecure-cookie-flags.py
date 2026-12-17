from fastapi import FastAPI, Response

app = FastAPI()


@app.post("/login")
async def login(response: Response):
    token = "session-token"
    # ruleid: vygl.python.fastapi.insecure-cookie-flags
    response.set_cookie(key="session", value=token)
    return {"ok": True}


@app.post("/login-partial")
async def login_partial(response: Response):
    token = "session-token"
    # ruleid: vygl.python.fastapi.insecure-cookie-flags
    response.set_cookie(key="session", value=token, httponly=True)
    return {"ok": True}


@app.post("/safe-login")
async def safe_login(response: Response):
    token = "session-token"
    # ok: vygl.python.fastapi.insecure-cookie-flags
    response.set_cookie(key="session", value=token, httponly=True, secure=True, samesite="lax")
    return {"ok": True}
