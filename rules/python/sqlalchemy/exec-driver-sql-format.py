from sqlalchemy import create_engine

engine = create_engine("postgresql://localhost/app")


def by_status(conn, status):
    # ruleid: vygl.python.sqlalchemy.exec-driver-sql-format
    return conn.exec_driver_sql("SELECT * FROM t WHERE status = '" + status + "'")


def by_status_fstring(conn, status):
    # ruleid: vygl.python.sqlalchemy.exec-driver-sql-format
    return conn.exec_driver_sql(f"SELECT * FROM t WHERE status = '{status}'")


def by_status_format(conn, status):
    # ruleid: vygl.python.sqlalchemy.exec-driver-sql-format
    return conn.exec_driver_sql("SELECT * FROM t WHERE status = '{}'".format(status))


def by_status_safe(conn, status):
    # ok: vygl.python.sqlalchemy.exec-driver-sql-format
    return conn.exec_driver_sql("SELECT * FROM t WHERE status = %s", (status,))


def all_rows(conn):
    # ok: vygl.python.sqlalchemy.exec-driver-sql-format
    return conn.exec_driver_sql("SELECT * FROM t")
