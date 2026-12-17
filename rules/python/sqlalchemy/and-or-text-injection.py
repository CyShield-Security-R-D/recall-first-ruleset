from sqlalchemy import and_, or_, text
from sqlalchemy.orm import Session
from flask import request

session = Session()


class User:
    active = None
    name = None


def find_and():
    name = request.args.get("name")
    # ruleid: vygl.python.sqlalchemy.and-or-text-injection
    return session.query(User).filter(and_(User.active == True, text("name = '" + name + "'"))).all()


def find_or():
    role = request.args["role"]
    # ruleid: vygl.python.sqlalchemy.and-or-text-injection
    return session.query(User).filter(or_(User.active == True, text(f"role = '{role}'"))).all()


def find_json_body():
    name = request.json["name"]
    # ruleid: vygl.python.sqlalchemy.and-or-text-injection
    return session.query(User).filter(and_(User.active == True, text("name = '" + name + "'"))).all()


def find_orm():
    name = request.args.get("name")
    # ok: vygl.python.sqlalchemy.and-or-text-injection
    return session.query(User).filter(and_(User.active == True, User.name == name)).all()


def find_constant():
    # ok: vygl.python.sqlalchemy.and-or-text-injection
    return session.query(User).filter(and_(User.active == True, text("deleted = false"))).all()
