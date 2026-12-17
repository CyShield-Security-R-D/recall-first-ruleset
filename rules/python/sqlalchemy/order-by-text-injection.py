from sqlalchemy import text
from sqlalchemy.orm import Session
from flask import request

session = Session()

ALLOWED_COLS = {"name": "name", "created": "created_at"}


class User:
    name = None


def list_sorted():
    col = request.args.get("sort")
    # ruleid: vygl.python.sqlalchemy.order-by-text-injection
    return session.query(User).order_by(text(col + " ASC")).all()


def list_grouped():
    col = request.args["group"]
    # ruleid: vygl.python.sqlalchemy.order-by-text-injection
    return session.query(User).group_by(text(f"{col}")).all()


def list_sorted_json():
    col = request.json["sort"]
    # ruleid: vygl.python.sqlalchemy.order-by-text-injection
    return session.query(User).order_by(text(col + " ASC")).all()


def list_sorted_allowlist():
    col = request.args.get("sort")
    safe = "created_at" if col == "created" else "name"
    # ok: vygl.python.sqlalchemy.order-by-text-injection
    return session.query(User).order_by(text(safe)).all()


def list_sorted_orm():
    # ok: vygl.python.sqlalchemy.order-by-text-injection
    return session.query(User).order_by(User.name).all()
