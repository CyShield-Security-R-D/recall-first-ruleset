from fastapi import FastAPI, Request
from pydantic import BaseModel
from sqlalchemy import create_engine, text

app = FastAPI()
engine = create_engine("postgresql://localhost/app")


class SearchBody(BaseModel):
    term: str


@app.get("/users/{user_id}")
async def get_user(user_id: str):
    conn = engine.connect()
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    return conn.execute(f"SELECT * FROM users WHERE id = '{user_id}'").fetchall()


@app.get("/search")
async def search(name: str):
    conn = engine.connect()
    query = "SELECT * FROM users WHERE name = '%s'" % name
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    return conn.execute(query).fetchall()


@app.get("/by-email")
async def by_email(email: str):
    conn = engine.connect()
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    return conn.execute(text(f"SELECT * FROM users WHERE email = '{email}'")).fetchall()


@app.get("/req")
async def via_request(request: Request):
    conn = engine.connect()
    raw = request.query_params["q"]
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    return conn.execute(f"SELECT * FROM users WHERE name = '{raw}'").fetchall()


@app.post("/body")
async def via_body(request: Request):
    conn = engine.connect()
    data = await request.json()
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    return conn.execute("SELECT * FROM t WHERE x = " + data["x"]).fetchall()


@app.get("/script/{name}")
async def script_route(name: str):
    conn = engine.raw_connection().cursor()
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    conn.executescript(f"DROP TABLE {name}")
    return "ok"


@app.get("/proc")
async def proc_route(p: str):
    conn = engine.raw_connection().cursor()
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    conn.callproc("sp_" + p, [])
    return "ok"


@app.get("/pg")
async def pg_route(name: str):
    conn = app.state.pg
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    await conn.fetch("SELECT * FROM users WHERE name = '" + name + "'")
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    await conn.fetchrow(f"SELECT * FROM users WHERE name = '{name}'")
    return "ok"


@app.get("/driver")
async def driver_route(name: str):
    conn = engine.connect()
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    conn.exec_driver_sql("SELECT * FROM t WHERE n = '" + name + "'")
    return "ok"


@app.get("/safe/{user_id}")
async def safe_get_user(user_id: str):
    conn = engine.connect()
    # ok: vygl.python.fastapi.sql-injection-fstring
    return conn.execute(text("SELECT * FROM users WHERE id = :id"), {"id": user_id}).fetchall()
