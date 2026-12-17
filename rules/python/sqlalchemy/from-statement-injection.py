from sqlalchemy import text
from sqlalchemy.orm import Session
from flask import request

session = Session()


class User:
    id = None


def get_user():
    uid = request.args.get("id")
    # ruleid: vygl.python.sqlalchemy.from-statement-injection
    return session.query(User).from_statement(text("SELECT * FROM users WHERE id = " + uid)).all()


def get_user_fstring():
    uid = request.args["id"]
    # ruleid: vygl.python.sqlalchemy.from-statement-injection
    return session.query(User).from_statement(text(f"SELECT * FROM users WHERE id = {uid}")).all()


def get_user_path_param():
    uid = request.path_params["id"]
    # ruleid: vygl.python.sqlalchemy.from-statement-injection
    return session.query(User).from_statement(text("SELECT * FROM users WHERE id = " + uid)).all()


def get_user_cookie():
    uid = request.cookies.get("uid")
    # ruleid: vygl.python.sqlalchemy.from-statement-injection
    return session.query(User).from_statement(text(f"SELECT * FROM users WHERE id = {uid}")).all()


def get_user_bound():
    uid = request.args.get("id")
    stmt = text("SELECT * FROM users WHERE id = :id").bindparams(id=uid)
    # ok: vygl.python.sqlalchemy.from-statement-injection
    return session.query(User).from_statement(stmt).all()


def get_user_constant():
    # ok: vygl.python.sqlalchemy.from-statement-injection
    return session.query(User).from_statement(text("SELECT * FROM users")).all()


def get_user_fixed_statement_on_filtered_query():
    # The query was filtered with a request value (bound by the ORM); the
    # textual statement is chosen by the application.
    uid = request.args.get("id")
    q = session.query(User).filter(User.id == uid)
    # ok: vygl.python.sqlalchemy.from-statement-injection
    return q.from_statement(text(load_statement("all_users"))).all()
