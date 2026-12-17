# Semantic tests for vygl.python.fastapi.sql-injection-fstring (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import asyncpg
from fastapi import Depends, FastAPI, Request
from pydantic import BaseModel
from sqlalchemy import select, text
from sqlalchemy.orm import Session

app = FastAPI()
RID = "fastapi-sql"


class Item(BaseModel):
    name: str


def get_db() -> Session: ...


def get_tenant() -> str:
    return "public"


@app.get("/search")
async def search(q: str, db: Session = Depends(get_db)):
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    return db.execute(text(f"SELECT * FROM items WHERE name = '{q}'")).fetchall()


@app.get("/pg")
async def pg_search(q: str):
    conn = await asyncpg.connect()
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    return await conn.fetch("SELECT * FROM items WHERE name = '" + q + "'")


@app.post("/items")
def create(item: Item, db: Session = Depends(get_db)):
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    db.execute(text("INSERT INTO items (name) VALUES ('%s')" % item.name))


@app.get("/raw")
async def raw_query(request: Request, db: Session = Depends(get_db)):
    sort = request.query_params.get("sort")
    # ruleid: vygl.python.fastapi.sql-injection-fstring
    return db.execute(text("SELECT * FROM items ORDER BY " + sort)).fetchall()


@app.get("/bound")
async def bound(q: str, db: Session = Depends(get_db)):
    # ok: vygl.python.fastapi.sql-injection-fstring
    return db.execute(text("SELECT * FROM items WHERE name = :q"), {"q": q}).fetchall()


@app.get("/pg-bound")
async def pg_bound(q: str):
    conn = await asyncpg.connect()
    # ok: vygl.python.fastapi.sql-injection-fstring
    return await conn.fetch("SELECT * FROM items WHERE name = $1", q)


@app.get("/orm")
async def orm(q: str, db: Session = Depends(get_db)):
    # ok: vygl.python.fastapi.sql-injection-fstring
    return db.execute(select(Item).where(Item.name == q)).fetchall()


@app.get("/items/{item_id}")
async def by_id(item_id: int, db: Session = Depends(get_db)):
    # todook: vygl.python.fastapi.sql-injection-fstring
    return db.execute(text(f"SELECT * FROM items WHERE id = {item_id}")).fetchall()


@app.get("/tenant")
async def tenant(tenant: str = Depends(get_tenant), db: Session = Depends(get_db)):
    # todook: vygl.python.fastapi.sql-injection-fstring
    return db.execute(text(f"SELECT * FROM {tenant}.items")).fetchall()


def run(db, name):
    # ruleid(opengrep): vygl.python.fastapi.sql-injection-fstring
    # ok(semgrep): vygl.python.fastapi.sql-injection-fstring
    return db.execute(text("SELECT * FROM items WHERE name = '" + name + "'")).fetchall()


@app.get("/delegated")
async def delegated(q: str, db: Session = Depends(get_db)):
    return run(db, q)


@app.get("/health")
async def health(db: Session = Depends(get_db)):
    # ok: vygl.python.fastapi.sql-injection-fstring
    return db.execute(text("SELECT 1")).scalar()
