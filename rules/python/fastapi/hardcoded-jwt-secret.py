import os

import jwt
from fastapi import FastAPI

app = FastAPI()


@app.post("/token")
async def issue_token(sub: str):
    # ruleid: vygl.python.fastapi.hardcoded-jwt-secret
    return jwt.encode({"sub": sub}, "super-secret-key", algorithm="HS256")


@app.get("/verify")
async def verify(token: str):
    # ruleid: vygl.python.fastapi.hardcoded-jwt-secret
    return jwt.decode(token, "super-secret-key", algorithms=["HS256"])


@app.post("/safe-token")
async def safe_token(sub: str):
    # ok: vygl.python.fastapi.hardcoded-jwt-secret
    return jwt.encode({"sub": sub}, os.environ["JWT_SECRET"], algorithm="HS256")
