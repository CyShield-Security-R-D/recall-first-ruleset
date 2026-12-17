import sqlalchemy
from sqlalchemy import table, Table, MetaData, select
from sqlalchemy.orm import aliased

metadata = MetaData()


def table_fstring(tenant):
    # ruleid: vygl.python.sqlalchemy.dynamic-table-alias-name-injection
    return table(f"orders_{tenant}")


def table_concat(suffix):
    # ruleid: vygl.python.sqlalchemy.dynamic-table-alias-name-injection
    return sqlalchemy.table("data_" + suffix)


def core_table_format(name):
    # ruleid: vygl.python.sqlalchemy.dynamic-table-alias-name-injection
    return Table("tbl_{}".format(name), metadata)


def alias_dynamic(sel, label):
    # ruleid: vygl.python.sqlalchemy.dynamic-table-alias-name-injection
    return sel.alias(f"a_{label}")


def cte_dynamic(sel, label):
    # ruleid: vygl.python.sqlalchemy.dynamic-table-alias-name-injection
    return sel.cte(name="cte_" + label)


def safe_static_table():
    # ok: vygl.python.sqlalchemy.dynamic-table-alias-name-injection
    return table("orders")
