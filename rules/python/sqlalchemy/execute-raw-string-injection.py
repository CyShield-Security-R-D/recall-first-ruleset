from sqlalchemy import text, select
from sqlalchemy.orm import Session
from flask import request

session = Session()
async_session = Session()


def list_orders():
    status = request.args.get("status")
    # ruleid: vygl.python.sqlalchemy.execute-raw-string-injection
    return session.execute("SELECT * FROM orders WHERE status = '" + status + "'")


def list_orders_fstring():
    cust = request.args["customer"]
    # ruleid: vygl.python.sqlalchemy.execute-raw-string-injection
    return session.execute(f"SELECT * FROM orders WHERE customer = '{cust}'")


def list_orders_format():
    region = request.form.get("region")
    # ruleid: vygl.python.sqlalchemy.execute-raw-string-injection
    return session.execute("SELECT * FROM orders WHERE region = '{}'".format(region))


def list_orders_async():
    status = request.json["status"]
    # ruleid: vygl.python.sqlalchemy.execute-raw-string-injection
    return async_session.execute("SELECT * FROM orders WHERE status = '" + status + "'")


def list_orders_path_param(order_id):
    oid = request.path_params["order_id"]
    # ruleid: vygl.python.sqlalchemy.execute-raw-string-injection
    return session.execute(f"SELECT * FROM orders WHERE id = {oid}")


def list_orders_safe_text():
    status = request.args.get("status")
    # ok: vygl.python.sqlalchemy.execute-raw-string-injection
    return session.execute(text("SELECT * FROM orders WHERE status = :s"), {"s": status})


def list_orders_constant():
    # ok: vygl.python.sqlalchemy.execute-raw-string-injection
    return session.execute("SELECT * FROM orders WHERE status = 'open'")


def list_orders_select_construct():
    status = request.args.get("status")
    # ok: vygl.python.sqlalchemy.execute-raw-string-injection
    return session.execute(select(Orders).where(Orders.status == status))


class Orders:
    status = None


def list_orders_bound_parameter():
    # The statement is built without request data; the request value is
    # passed as a bound parameter.
    status = request.args.get("status")
    stmt = load_statement("orders_by_status")
    # ok: vygl.python.sqlalchemy.execute-raw-string-injection
    return session.execute(stmt, {"s": status})
