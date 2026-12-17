from urllib.parse import quote

import httpx
import requests
from fastapi import Depends, FastAPI
from pydantic import BaseModel

app = FastAPI()


class Settings(BaseModel):
    audit_webhook: str = "https://audit.internal.example.com/events"


def get_settings() -> Settings:
    return Settings()


@app.get("/preview")
async def preview(url: str):
    resp = httpx.get(url, timeout=5.0)
    return {"status": resp.status_code}


@app.post("/audit")
async def audit(event: dict, settings: Settings = Depends(get_settings)):
    return requests.post(settings.audit_webhook, json=event, timeout=5).status_code


@app.get("/partner/users/{user_id}")
async def partner_user(user_id: str):
    return httpx.get("https://api.partner.example.com/users/" + quote(user_id, safe="")).json()
