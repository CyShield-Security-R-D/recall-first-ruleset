from sqlalchemy import text
from sqlalchemy.orm import Session
from flask import request

session = Session()


class User:
    name = None
    role = None


def filter_concat():
    name = request.args.get("name")
    # ruleid: vygl.python.sqlalchemy.filter-text-injection
    return session.query(User).filter(text("name = '" + name + "'")).all()


def where_fstring():
    role = request.args["role"]
    # ruleid: vygl.python.sqlalchemy.filter-text-injection
    return session.query(User).where(text(f"role = '{role}'")).all()


def having_format():
    cnt = request.form.get("min")
    # ruleid: vygl.python.sqlalchemy.filter-text-injection
    return session.query(User).having(text("count(*) > {}".format(cnt))).all()


def filter_path_param():
    name = request.path_params["name"]
    # ruleid: vygl.python.sqlalchemy.filter-text-injection
    return session.query(User).filter(text("name = '" + name + "'")).all()


def filter_header():
    role = request.headers.get("X-Role")
    # ruleid: vygl.python.sqlalchemy.filter-text-injection
    return session.query(User).where(text(f"role = '{role}'")).all()


def filter_orm_expr():
    name = request.args.get("name")
    # ok: vygl.python.sqlalchemy.filter-text-injection
    return session.query(User).filter(User.name == name).all()


def filter_bound_text():
    name = request.args.get("name")
    # ok: vygl.python.sqlalchemy.filter-text-injection
    return session.query(User).filter(text("name = :n")).params(n=name).all()


def filter_fixed_text_and_bound_value():
    # The textual fragment is chosen by the application; the request value is
    # compared through the ORM, which binds it.
    name = request.args.get("name")
    # ok: vygl.python.sqlalchemy.filter-text-injection
    return session.query(User).filter(text(pick_visibility_clause()), User.name == name).all()
