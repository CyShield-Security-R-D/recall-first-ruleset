import sqlalchemy
from sqlalchemy import literal_column, column, select

ALLOWED = {"name": column("name"), "age": column("age")}


def pick_fstring(col):
    # ruleid: vygl.python.sqlalchemy.literal-column-format
    return select(literal_column(f"{col}"))


def pick_concat(col):
    # ruleid: vygl.python.sqlalchemy.literal-column-format
    return select(sqlalchemy.literal_column("t." + col))


def pick_column_fmt(col):
    # ruleid: vygl.python.sqlalchemy.literal-column-format
    return select(column("{}".format(col)))


def pick_allowlist(col):
    safe = ALLOWED.get(col, ALLOWED["name"])
    # ok: vygl.python.sqlalchemy.literal-column-format
    return select(safe)


def pick_constant():
    # ok: vygl.python.sqlalchemy.literal-column-format
    return select(literal_column("created_at"))
