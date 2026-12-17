# Semantic tests for vygl.python.sqlalchemy.text-sql-injection (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
from fastapi import FastAPI
from flask import Flask, request
from sqlalchemy import create_engine, literal_column, text

app = Flask(__name__)
api = FastAPI()
engine = create_engine("sqlite://")


@app.route("/by-name")
def by_name():
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.text-sql-injection
        return str(conn.execute(text(f"SELECT * FROM users WHERE name = '{request.args['q']}'")).all())


@app.route("/sorted")
def sorted_users():
    order = request.args.get("order")
    # ruleid: vygl.python.sqlalchemy.text-sql-injection
    stmt = text("SELECT * FROM users ORDER BY " + order)
    with engine.connect() as conn:
        return str(conn.execute(stmt).all())


@app.route("/bound")
def bound():
    with engine.connect() as conn:
        # ok: vygl.python.sqlalchemy.text-sql-injection
        stmt = text("SELECT * FROM users WHERE id = :id").bindparams(id=request.args["id"])
        return str(conn.execute(stmt).all())


@app.route("/literal-column")
def literal_col():
    # todoruleid: vygl.python.sqlalchemy.text-sql-injection
    col = literal_column(request.args["col"])
    return str(col)


@api.get("/fastapi")
async def fastapi_param(name: str):
    with engine.connect() as conn:
        # todoruleid: vygl.python.sqlalchemy.text-sql-injection
        return conn.execute(text(f"SELECT * FROM users WHERE name = '{name}'")).all()


@app.route("/numeric")
def numeric():
    uid = int(request.args["id"])
    with engine.connect() as conn:
        # todook: vygl.python.sqlalchemy.text-sql-injection
        return str(conn.execute(text(f"SELECT * FROM users WHERE id = {uid}")).all())


@app.route("/static")
def static():
    with engine.connect() as conn:
        # ok: vygl.python.sqlalchemy.text-sql-injection
        return str(conn.execute(text("SELECT count(*) FROM users")).scalar())
