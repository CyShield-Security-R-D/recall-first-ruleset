import hashlib
import ssl

import httpx
import requests
from fastapi import FastAPI

app = FastAPI()


@app.post("/register")
async def register(password: str):
    # ruleid: vygl.python.fastapi.weak-hash-password
    pwd_hash = hashlib.md5(password.encode()).hexdigest()
    return {"hash": pwd_hash}


@app.post("/login")
async def login(passwd: str):
    # ruleid: vygl.python.fastapi.weak-hash-password
    return hashlib.sha256(passwd.encode()).hexdigest()


@app.get("/fetch")
async def fetch(url: str):
    # ruleid: vygl.python.fastapi.weak-hash-password
    return requests.get(url, verify=False).text


@app.get("/fetch2")
async def fetch2(url: str):
    # ruleid: vygl.python.fastapi.weak-hash-password
    async with httpx.AsyncClient(verify=False) as client:
        return (await client.get(url)).text


def insecure_ctx():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS)
    # ruleid: vygl.python.fastapi.weak-hash-password
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


@app.post("/safe-register")
async def safe_register(password: str):
    salt = b"random-salt"
    # ok: vygl.python.fastapi.weak-hash-password
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 200000)


def file_checksum(path: str):
    # ok: vygl.python.fastapi.weak-hash-password
    return hashlib.md5(open(path, "rb").read()).hexdigest()
