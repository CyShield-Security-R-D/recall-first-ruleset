import sqlalchemy
from sqlalchemy import text, distinct, select
from sqlalchemy.orm import Session
from flask import request

session = Session()


class Event:
    pass


def distinct_on_request():
    col = request.args.get("col")
    q = session.query(Event)
    # ruleid: vygl.python.sqlalchemy.distinct-text-injection
    return q.distinct(text(col))


def having_request():
    expr = request.form["expr"]
    q = session.query(Event)
    # ruleid: vygl.python.sqlalchemy.distinct-text-injection
    return q.having(sqlalchemy.text("count(*) > " + expr))


def standalone_distinct():
    col = request.json["order"]
    # ruleid: vygl.python.sqlalchemy.distinct-text-injection
    return select(Event).distinct(distinct(text(f"{col}")))


def safe_distinct_constant():
    q = session.query(Event)
    # ok: vygl.python.sqlalchemy.distinct-text-injection
    return q.distinct(text("created_at"))


def distinct_fixed_on_filtered_query():
    # The query was filtered with a request value (bound by the ORM); the
    # DISTINCT expression itself is chosen by the application.
    owner = request.args.get("owner")
    q = session.query(Event).filter(Event.owner == owner)
    # ok: vygl.python.sqlalchemy.distinct-text-injection
    return q.distinct(text(pick_distinct_expression()))
