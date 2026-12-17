import sqlalchemy
from sqlalchemy import text, create_engine
from flask import request

engine = create_engine("postgresql://localhost/app")


def search_by_name():
    name = request.args.get("name")
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.text-sql-injection
        stmt = sqlalchemy.text("SELECT * FROM users WHERE name = '" + name + "'")
        return conn.execute(stmt).fetchall()


def search_fstring():
    uid = request.args["uid"]
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.text-sql-injection
        stmt = text(f"SELECT * FROM users WHERE id = {uid}")
        return conn.execute(stmt).fetchall()


def search_format():
    email = request.form.get("email")
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.text-sql-injection
        return conn.execute(text("SELECT * FROM users WHERE email = '{}'".format(email)))


def search_percent():
    role = request.values.get("role")
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.text-sql-injection
        return conn.execute(text("SELECT * FROM users WHERE role = '%s'" % role))


def search_json_body():
    name = request.json["name"]
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.text-sql-injection
        stmt = sqlalchemy.text("SELECT * FROM users WHERE name = '" + name + "'")
        return conn.execute(stmt).fetchall()


def search_path_param():
    uid = request.path_params["uid"]
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.text-sql-injection
        return conn.execute(text(f"SELECT * FROM users WHERE id = {uid}"))


def search_safe_bound():
    name = request.args.get("name")
    with engine.connect() as conn:
        # ok: vygl.python.sqlalchemy.text-sql-injection
        stmt = text("SELECT * FROM users WHERE name = :name")
        return conn.execute(stmt, {"name": name}).fetchall()


def search_constant():
    with engine.connect() as conn:
        # ok: vygl.python.sqlalchemy.text-sql-injection
        return conn.execute(text("SELECT * FROM users WHERE active = TRUE"))
