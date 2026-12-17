import sqlalchemy
from sqlalchemy import text, select, Column, Integer
from sqlalchemy.orm import Session
from flask import request

session = Session()


class User:
    id = Column(Integer)


def textual_select_columns():
    col = request.args.get("col")
    # ruleid: vygl.python.sqlalchemy.text-columns-textual-select-injection
    stmt = text("SELECT " + col + " FROM users").columns(User.id)
    return session.execute(stmt)


def textual_select_fstring_columns():
    table = request.json["table"]
    # ruleid: vygl.python.sqlalchemy.text-columns-textual-select-injection
    stmt = text(f"SELECT id FROM {table}").columns(User.id)
    return session.execute(stmt)


def textual_bindparams_format():
    where = request.query_params["where"]
    # ruleid: vygl.python.sqlalchemy.text-columns-textual-select-injection
    stmt = sqlalchemy.text("SELECT * FROM users WHERE {}".format(where)).bindparams()
    return session.execute(stmt)


def from_statement_on_select():
    raw = request.GET.get("sql")
    # ruleid: vygl.python.sqlalchemy.text-columns-textual-select-injection
    return session.execute(select(User).from_statement(text("SELECT * FROM users WHERE " + raw)))


def safe_columns():
    # ok: vygl.python.sqlalchemy.text-columns-textual-select-injection
    stmt = text("SELECT id, name FROM users").columns(User.id)
    return session.execute(stmt)
