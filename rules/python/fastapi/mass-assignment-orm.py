from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()


class User:
    def __init__(self, **kwargs):
        ...


class UserIn(BaseModel):
    name: str
    email: str


def get_session():
    ...


@app.post("/users")
async def create_user(request: Request):
    data = await request.json()
    # ruleid: vygl.python.fastapi.mass-assignment-orm
    user = User(**data)
    return {"id": getattr(user, "id", None)}


@app.post("/users/pydantic")
async def create_user2(body: UserIn):
    payload = body.dict()
    # ruleid: vygl.python.fastapi.mass-assignment-orm
    user = User(**payload)
    return user


@app.post("/users/merge")
async def merge_user(request: Request):
    data = await request.json()
    session = get_session()
    # ruleid: vygl.python.fastapi.mass-assignment-orm
    return session.merge(User(**data))


@app.post("/safe")
async def safe_create(body: UserIn):
    # ok: vygl.python.fastapi.mass-assignment-orm
    user = User(name=body.name, email=body.email)
    return user


def build_from_config(cfg):
    # Not a FastAPI route handler; `cfg.dict()` is an ordinary method call. The
    # old rule sourced any `.dict()`/`.model_dump()`; anchored to a route it does
    # not, so this out-of-scope construction is not flagged.
    data = cfg.dict()
    # ok: vygl.python.fastapi.mass-assignment-orm
    return User(**data)
