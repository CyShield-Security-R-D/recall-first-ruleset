from sqlalchemy import create_engine, text
from flask import request

engine = create_engine("postgresql://localhost/app")


def report_by_year():
    year = request.args.get("year")
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.engine-execute-injection
        return conn.exec_driver_sql("SELECT * FROM sales WHERE year = " + year)


def report_fstring():
    dept = request.args["dept"]
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.engine-execute-injection
        return conn.exec_driver_sql(f"SELECT * FROM sales WHERE dept = '{dept}'")


def report_json_body():
    year = request.json["year"]
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.engine-execute-injection
        return conn.exec_driver_sql("SELECT * FROM sales WHERE year = " + year)


def engine_execute_legacy():
    dept = request.args.get("dept")
    # ruleid: vygl.python.sqlalchemy.engine-execute-injection
    return engine.execute("SELECT * FROM sales WHERE dept = '" + dept + "'")


def connection_execute_rawstring():
    dept = request.args["dept"]
    with engine.connect() as conn:
        # ruleid: vygl.python.sqlalchemy.engine-execute-injection
        return conn.execute(f"SELECT * FROM sales WHERE dept = '{dept}'")


def report_safe():
    year = request.args.get("year")
    with engine.connect() as conn:
        # ok: vygl.python.sqlalchemy.engine-execute-injection
        return conn.exec_driver_sql("SELECT * FROM sales WHERE year = %s", (year,))


def report_constant():
    with engine.connect() as conn:
        # ok: vygl.python.sqlalchemy.engine-execute-injection
        return conn.exec_driver_sql("SELECT count(*) FROM sales")


def execute_safe_text():
    dept = request.args.get("dept")
    with engine.connect() as conn:
        # ok: vygl.python.sqlalchemy.engine-execute-injection
        return conn.execute(text("SELECT * FROM sales WHERE dept = :d"), {"d": dept})


def report_bound_parameter():
    # The statement text is built without request data; the request value is
    # passed as a bound parameter.
    year = request.args.get("year")
    stmt = load_statement("sales_by_year")
    with engine.connect() as conn:
        # ok: vygl.python.sqlalchemy.engine-execute-injection
        return conn.exec_driver_sql(stmt, (year,))
