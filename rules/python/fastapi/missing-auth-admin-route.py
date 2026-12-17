from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Header, Request, Security

app = FastAPI()
router = APIRouter()


def require_admin():
    ...


def get_current_user():
    ...


# ruleid: vygl.python.fastapi.missing-auth-admin-route
@app.delete("/admin/users/{user_id}")
async def delete_user(user_id: int):
    return {"deleted": user_id}


# ruleid: vygl.python.fastapi.missing-auth-admin-route
@app.post("/orders")
async def create_order(amount: int):
    return {"amount": amount}


# ruleid: vygl.python.fastapi.missing-auth-admin-route
@app.put("/account/email")
def update_email(email: str):
    return {"email": email}


# ok: vygl.python.fastapi.missing-auth-admin-route
@app.post("/admin/settings", dependencies=[Depends(require_admin)])
async def update_settings(value: str):
    return {"value": value}


# ok: vygl.python.fastapi.missing-auth-admin-route
@app.delete("/admin/reports/{rid}")
async def delete_report(rid: int, admin=Depends(require_admin)):
    return {"deleted": rid}


# ok: vygl.python.fastapi.missing-auth-admin-route
@app.post("/items")
async def create_item(name: str, user: str = Depends(get_current_user)):
    return {"name": name}


# ok: vygl.python.fastapi.missing-auth-admin-route
@app.get("/health")
async def health():
    return {"status": "ok"}


# Authentication recognised by the rule besides Depends(...) defaults.

# ok: vygl.python.fastapi.missing-auth-admin-route
@app.post("/reports")
async def create_report(name: str, user: Annotated[str, Depends(get_current_user)]):
    return {"name": name}


# ok: vygl.python.fastapi.missing-auth-admin-route
@app.delete("/reports/{rid}")
async def remove_report(rid: int, user=Security(get_current_user, scopes=["reports"])):
    return {"deleted": rid}


# ok: vygl.python.fastapi.missing-auth-admin-route
@app.get("/internal/tools")
async def list_tools(request: Request, authorization: str | None = Header(default=None)):
    principal = _resolve_principal(request, authorization)
    return {"tools": [], "who": principal}


# ok: vygl.python.fastapi.missing-auth-admin-route
@app.delete("/internal/key")
async def clear_key(request: Request):
    if not _authorized(request):
        return {"ok": False}
    return {"ok": True}


secured = APIRouter(dependencies=[Depends(require_admin)])


# ok: vygl.python.fastapi.missing-auth-admin-route
@secured.post("/admin/rotate")
async def rotate(value: str):
    return {"value": value}


mounted = APIRouter()


# ok: vygl.python.fastapi.missing-auth-admin-route
@mounted.put("/admin/flags")
async def set_flag(value: str):
    return {"value": value}


app.include_router(mounted, prefix="/v2", dependencies=[Depends(require_admin)])


# A header that is not a credential and a helper call that is not an auth check
# do not count as authentication.
# ruleid: vygl.python.fastapi.missing-auth-admin-route
@app.post("/admin/purge")
async def purge(request: Request, x_request_id: str | None = Header(default=None)):
    audit_log(request, x_request_id)
    return {"purged": True}


# A helper whose name merely mentions "user" and that is given business data, not the
# request or a credential, is not an authentication check.
# ruleid: vygl.python.fastapi.missing-auth-admin-route
@app.post("/admin/users")
async def create_user(body: dict):
    if check_user_exists(body["name"]):
        return {"error": "exists"}
    return {"ok": True}


# A header that is not a credential.
# ruleid: vygl.python.fastapi.missing-auth-admin-route
@app.post("/payments")
async def pay(body: dict, x_idempotency_key: str | None = Header(default=None)):
    return {"ok": True}


no_deps = APIRouter(dependencies=[])


# An empty dependency list protects nothing.
# ruleid: vygl.python.fastapi.missing-auth-admin-route
@no_deps.post("/admin/rotate-all")
async def rotate_all(value: str):
    return {"value": value}


# ok: vygl.python.fastapi.missing-auth-admin-route
@app.put("/admin/flags-checked")
async def set_flag_checked(request: Request, value: str):
    user = await get_current_user(request)
    return {"value": value, "by": user}
