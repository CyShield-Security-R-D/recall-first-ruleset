from fastapi import FastAPI, Request

app = FastAPI()


class Coll:
    def find(self, *a, **k):
        ...

    def find_one(self, *a, **k):
        ...

    def delete_many(self, *a, **k):
        ...


collection = Coll()


@app.post("/search")
async def search(request: Request):
    query = await request.json()
    # ruleid: vygl.python.fastapi.nosql-injection-mongo
    return list(collection.find(query))


@app.post("/login")
async def login(request: Request):
    creds = await request.json()
    # ruleid: vygl.python.fastapi.nosql-injection-mongo
    return collection.find_one(creds)


@app.post("/purge")
async def purge(request: Request):
    flt = await request.form()
    # ruleid: vygl.python.fastapi.nosql-injection-mongo
    return collection.delete_many(flt)


@app.post("/safe-login")
async def safe_login(request: Request):
    creds = await request.json()
    # ok: vygl.python.fastapi.nosql-injection-mongo
    return collection.find_one({"email": str(creds["email"])})


@app.post("/recent")
async def recent(request: Request):
    # The filter is constant; the request value only bounds the result size.
    body = await request.json()
    public_filter = build_public_filter()
    # ok: vygl.python.fastapi.nosql-injection-mongo
    return list(collection.find(public_filter, limit=body["limit"]))
