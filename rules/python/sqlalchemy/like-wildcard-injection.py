from sqlalchemy.orm import Session
from flask import request

session = Session()


class Product:
    name = None


def search_concat():
    term = request.args.get("q")
    # ruleid: vygl.python.sqlalchemy.like-wildcard-injection
    return session.query(Product).filter(Product.name.like("%" + term + "%")).all()


def search_ilike_fstring():
    term = request.args["q"]
    # ruleid: vygl.python.sqlalchemy.like-wildcard-injection
    return session.query(Product).filter(Product.name.ilike(f"%{term}%")).all()


def search_json_body():
    term = request.json["q"]
    # ruleid: vygl.python.sqlalchemy.like-wildcard-injection
    return session.query(Product).filter(Product.name.like("%" + term + "%")).all()


def search_escaped():
    term = request.args.get("q")
    safe = term.replace("%", "\\%").replace("_", "\\_")
    # ok: vygl.python.sqlalchemy.like-wildcard-injection
    return session.query(Product).filter(Product.name.like("%" + safe + "%", escape="\\")).all()


def search_constant():
    # ok: vygl.python.sqlalchemy.like-wildcard-injection
    return session.query(Product).filter(Product.name.like("widget%")).all()
