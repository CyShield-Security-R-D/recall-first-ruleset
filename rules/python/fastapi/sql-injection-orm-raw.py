from fastapi import FastAPI, Request
from sqlalchemy import text, literal_column, column, table
from sqlalchemy.orm import Session

app = FastAPI()


def get_session() -> Session:
    ...


@app.get("/scalars/{name}")
async def by_name(name: str):
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.scalars(text(f"SELECT * FROM users WHERE name = '{name}'")).all()


@app.get("/exec/{uid}")
async def by_id(uid: str):
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.execute(text("SELECT * FROM users WHERE id = " + uid)).fetchall()


@app.get("/driver/{tbl}")
async def driver(tbl: str):
    conn = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return conn.exec_driver_sql(f"SELECT * FROM {tbl}").fetchall()


@app.get("/filter")
async def do_filter(request: Request):
    q = request.query_params["q"]
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.query(object).filter(text(f"name = '{q}'")).all()


@app.get("/order")
async def do_order(col: str):
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.query(object).order_by(text("created_at " + col)).all()


@app.get("/stmt/{raw}")
async def do_stmt(raw: str):
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.query(object).from_statement(text(f"SELECT * FROM t WHERE x = {raw}")).all()


@app.get("/scalar/{name}")
async def do_scalar(name: str):
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.scalar(text(f"SELECT id FROM users WHERE name = '{name}'"))


@app.get("/exec2/{name}")
async def do_exec(name: str):
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.exec(text(f"SELECT * FROM users WHERE name = '{name}'"))


@app.get("/having")
async def do_having(request: Request):
    h = request.headers["X-H"]
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.query(object).having(text(f"count(*) > {h}")).all()


@app.get("/groupby")
async def do_group(col: str):
    db = get_session()
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return db.query(object).group_by(text(col)).all()


@app.get("/litcol/{col}")
async def do_litcol(col: str):
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return literal_column(f"{col}")


@app.get("/column/{col}")
async def do_column(col: str):
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return column(col)


@app.get("/table/{tbl}")
async def do_table(tbl: str):
    # ruleid: vygl.python.fastapi.sql-injection-orm-raw
    return table(tbl)


@app.get("/safe/{uid}")
async def safe(uid: str):
    db = get_session()
    # ok: vygl.python.fastapi.sql-injection-orm-raw
    return db.execute(text("SELECT * FROM users WHERE id = :id"), {"id": uid}).fetchall()


@app.get("/safe-text/{uid}")
async def safe_text(uid: str):
    # ok: vygl.python.fastapi.sql-injection-orm-raw
    return text("SELECT * FROM users WHERE id = :id")


@app.get("/bound/{name}")
async def by_name_bound(name: str):
    # The statement text is loaded without request data; the request value is
    # passed as a bound parameter.
    db = get_session()
    # ok: vygl.python.fastapi.sql-injection-orm-raw
    return db.execute(text(load_statement("users_by_name")), {"name": name}).fetchall()
