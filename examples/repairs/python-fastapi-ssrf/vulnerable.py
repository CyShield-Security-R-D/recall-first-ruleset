"""Repair example for vygl.python.fastapi.ssrf-outbound-request -- VULNERABLE version.

A link-preview endpoint fetches whatever URL the client supplies.
"""
import httpx
from fastapi import FastAPI

app = FastAPI()


@app.get("/preview")
async def preview(url: str):
    resp = httpx.get(url, timeout=5.0)
    return {"status": resp.status_code, "title": resp.text[:80]}
