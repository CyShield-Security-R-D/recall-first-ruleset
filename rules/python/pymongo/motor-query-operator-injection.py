from fastapi import FastAPI, Request

app = FastAPI()
db = None


# ---------------------------------------------------------------------------
# TRUE POSITIVES — raw request values into Motor async query filters
# ---------------------------------------------------------------------------

@app.post("/login")
async def login(request: Request):
    body = await request.json()
    username = body["username"]
    # ruleid: vygl.python.pymongo.motor-query-operator-injection
    return await db.users.find_one({"username": username})


@app.get("/user")
async def user(request: Request):
    uid = request.query_params.get("id")
    # ruleid: vygl.python.pymongo.motor-query-operator-injection
    return await db.users.find_one({"_id": uid})


@app.post("/delete")
async def delete(request: Request):
    body = await request.json()
    # ruleid: vygl.python.pymongo.motor-query-operator-injection
    await db.users.delete_one({"name": body["name"]})
    return {"ok": True}


@app.get("/list")
async def list_users(request: Request):
    status = request.query_params.get("status")
    # ruleid: vygl.python.pymongo.motor-query-operator-injection
    cursor = db.users.find({"status": status})
    return [doc async for doc in cursor]


# ---------------------------------------------------------------------------
# SAFE — coerced to scalar / constant filter
# ---------------------------------------------------------------------------

@app.get("/safe")
async def safe(request: Request):
    uid = request.query_params.get("id")
    # ok: vygl.python.pymongo.motor-query-operator-injection
    return await db.users.find_one({"_id": str(uid)})
