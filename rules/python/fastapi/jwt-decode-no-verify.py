import jwt
from fastapi import FastAPI, Header

app = FastAPI()
SECRET = "change-me-in-prod"


@app.get("/me")
async def me(authorization: str = Header(...)):
    token = authorization.removeprefix("Bearer ")
    # ruleid: vygl.python.fastapi.jwt-decode-no-verify
    claims = jwt.decode(token, SECRET, algorithms=["HS256"], options={"verify_signature": False})
    return claims


@app.get("/legacy")
async def legacy(authorization: str = Header(...)):
    token = authorization.removeprefix("Bearer ")
    # ruleid: vygl.python.fastapi.jwt-decode-no-verify
    return jwt.decode(token, SECRET, verify=False)


@app.get("/none")
async def alg_none(authorization: str = Header(...)):
    token = authorization.removeprefix("Bearer ")
    # ruleid: vygl.python.fastapi.jwt-decode-no-verify
    return jwt.decode(token, SECRET, algorithms=["none"])


@app.get("/empty")
async def alg_empty(authorization: str = Header(...)):
    token = authorization.removeprefix("Bearer ")
    # ruleid: vygl.python.fastapi.jwt-decode-no-verify
    return jwt.decode(token, SECRET, algorithms=[])


@app.get("/missing")
async def alg_missing(authorization: str = Header(...)):
    token = authorization.removeprefix("Bearer ")
    # ruleid: vygl.python.fastapi.jwt-decode-no-verify
    return jwt.decode(token, SECRET)


@app.get("/confusion")
async def alg_confusion(authorization: str = Header(...)):
    token = authorization.removeprefix("Bearer ")
    # ruleid: vygl.python.fastapi.jwt-decode-no-verify
    return jwt.decode(token, SECRET, algorithms=["HS256", "RS256"])


@app.get("/safe-me")
async def safe_me(authorization: str = Header(...)):
    token = authorization.removeprefix("Bearer ")
    # ok: vygl.python.fastapi.jwt-decode-no-verify
    return jwt.decode(token, SECRET, algorithms=["HS256"])
