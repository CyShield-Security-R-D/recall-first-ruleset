import sqlalchemy
from sqlalchemy import text, select, func
from sqlalchemy.orm import Session
from flask import request

session = Session()


class User:
    pass


def select_text_column():
    col = request.args.get("col")
    # ruleid: vygl.python.sqlalchemy.func-raw-clause-injection
    return session.execute(select(text("id, " + col)))


def select_text_fstring():
    expr = request.json["expr"]
    # ruleid: vygl.python.sqlalchemy.func-raw-clause-injection
    return session.execute(sqlalchemy.select(text(f"{expr}")))


def func_text_arg():
    arg = request.query_params["arg"]
    # ruleid: vygl.python.sqlalchemy.func-raw-clause-injection
    return session.execute(select(func.coalesce(text(arg))))


def func_text_format():
    arg = request.form.get("a")
    # ruleid: vygl.python.sqlalchemy.func-raw-clause-injection
    return session.execute(select(func.sum(text("amount + {}".format(arg)))))


def safe_select_constant():
    # ok: vygl.python.sqlalchemy.func-raw-clause-injection
    return session.execute(select(text("id, name")))
