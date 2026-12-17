import sqlalchemy
from sqlalchemy import text, bindparam, literal, select
from sqlalchemy.orm import Session
from flask import request

session = Session()


class User:
    pass


def limit_literal_execute():
    limit = request.args.get("limit")
    stmt = text("SELECT * FROM users LIMIT :n")
    # ruleid: vygl.python.sqlalchemy.text-bindparam-literal-execute-taint
    stmt = stmt.bindparams(bindparam("n", limit, literal_execute=True))
    return session.execute(stmt)


def literal_inline():
    val = request.json["v"]
    # ruleid: vygl.python.sqlalchemy.text-bindparam-literal-execute-taint
    return select(User).where(literal(val))


def safe_bound_param():
    limit = request.args.get("limit")
    stmt = text("SELECT * FROM users LIMIT :n")
    # ok: vygl.python.sqlalchemy.text-bindparam-literal-execute-taint
    return session.execute(stmt, {"n": limit})


# Mitigation named by the message: when inline rendering is genuinely required
# (LIMIT/OFFSET), strictly validate the value first — coerce to an integer, or
# look it up in an allow-list — before binding it with literal_execute=True.
ALLOWED_SORT_COLUMNS = {"name": "name", "created_at": "created_at"}


def limit_literal_execute_validated():
    limit = int(request.args.get("limit", 10))
    stmt = text("SELECT * FROM users LIMIT :n")
    # ok: vygl.python.sqlalchemy.text-bindparam-literal-execute-taint
    stmt = stmt.bindparams(bindparam("n", limit, literal_execute=True))
    return session.execute(stmt)


def literal_inline_allowlisted():
    sort = ALLOWED_SORT_COLUMNS[request.args.get("sort", "name")]
    # ok: vygl.python.sqlalchemy.text-bindparam-literal-execute-taint
    return select(User).where(literal(sort))
