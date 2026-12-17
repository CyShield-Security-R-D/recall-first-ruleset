"""Repair example for vygl.python.fastapi.ssrf-outbound-request -- REPAIRED version.

ssrf#allowlist-destination: parse the URL, require https and an exact host from a
fixed allow-list, rebuild the URL from the parsed parts, and do not follow redirects.
"""
from urllib.parse import urlsplit, urlunsplit

import httpx
from fastapi import FastAPI, HTTPException

app = FastAPI()
ALLOWED_HOSTS = {"news.example.org", "blog.example.org"}


def validated(url: str) -> str:
    parts = urlsplit(url)
    if parts.scheme != "https" or parts.hostname not in ALLOWED_HOSTS or parts.port not in (
            None, 443) or parts.username or parts.password:
        raise HTTPException(status_code=400, detail="destination not allowed")
    return urlunsplit(("https", parts.hostname, parts.path or "/", parts.query, ""))


@app.get("/preview")
async def preview(url: str):
    resp = httpx.get(validated(url), timeout=5.0, follow_redirects=False)
    return {"status": resp.status_code, "title": resp.text[:80]}
