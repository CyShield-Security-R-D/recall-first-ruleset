from fastapi import APIRouter, Depends, FastAPI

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
