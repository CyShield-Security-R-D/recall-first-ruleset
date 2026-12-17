import sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy.engine import URL, make_url
from flask import request


def engine_fstring():
    tenant = request.args.get("tenant")
    # ruleid: vygl.python.sqlalchemy.engine-url-from-input-credentials
    return create_engine(f"postgresql://app@db/{tenant}")


def engine_concat():
    host = request.json["host"]
    # ruleid: vygl.python.sqlalchemy.engine-url-from-input-credentials
    return sqlalchemy.create_engine("postgresql://app@" + host + "/app")


def engine_format():
    db = request.query_params["db"]
    # ruleid: vygl.python.sqlalchemy.engine-url-from-input-credentials
    return create_engine("mysql://u:p@h/{}".format(db))


def engine_safe_url_create():
    db = request.args.get("db")
    # ok: vygl.python.sqlalchemy.engine-url-from-input-credentials
    url = URL.create("postgresql", host="db", username="app", database=db)
    return create_engine(url)
