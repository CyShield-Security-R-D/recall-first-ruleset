import sqlalchemy
from sqlalchemy import text


def build_concat(name):
    # ruleid: vygl.python.sqlalchemy.text-string-format
    return sqlalchemy.text("SELECT * FROM t WHERE name = '" + name + "'")


def build_format(col, val):
    # ruleid: vygl.python.sqlalchemy.text-string-format
    return text("SELECT * FROM t WHERE {} = '{}'".format(col, val))


def build_percent(val):
    # ruleid: vygl.python.sqlalchemy.text-string-format
    return text("SELECT * FROM t WHERE id = %s" % val)


def build_fstring(val):
    # ruleid: vygl.python.sqlalchemy.text-string-format
    return text(f"SELECT * FROM t WHERE id = {val}")


def build_bound():
    # ok: vygl.python.sqlalchemy.text-string-format
    return text("SELECT * FROM t WHERE id = :id")


def build_literal_concat():
    # ok: vygl.python.sqlalchemy.text-string-format
    return text("SELECT * " + "FROM t")
