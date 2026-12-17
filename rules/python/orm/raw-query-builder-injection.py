import os
import sys

import peewee
import pandas as pd
from peewee import SQL, RawQuery


def peewee_sql():
    name = sys.argv[1]
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return SQL("name = '" + name + "'")


def peewee_model_raw(request):
    name = request.args.get("name")
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return User.raw(f"SELECT * FROM users WHERE name = '{name}'")


def peewee_execute_sql(request):
    name = request.GET.get("name")
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return db.execute_sql("SELECT * FROM users WHERE name = '%s'" % name)


def tortoise_raw(request):
    name = request.query_params.get("name")
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return conn.execute_query("SELECT * FROM users WHERE name = '" + name + "'")


def pony_select():
    role = os.environ["ROLE"]
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return db.select(f"SELECT * FROM users WHERE role = '{role}'")


def pony_execute(request):
    role = request.args.get("role")
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return db.execute("SELECT * FROM users WHERE role = '" + role + "'")


def peewee_rawquery(request):
    name = request.args.get("name")
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return RawQuery(f"SELECT * FROM users WHERE name = '{name}'")


def databases_fetch_positional(request):
    name = request.args["name"]
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return db.fetch_one("SELECT * FROM users WHERE name = '" + name + "'")


def tortoise_query_dict(request):
    name = request.query_params["name"]
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return conn.execute_query_dict(f"SELECT * FROM users WHERE name = '{name}'")


def databases_fetch(request):
    name = request.args["name"]
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return db.fetch_all(query="SELECT * FROM users WHERE name = '" + name + "'")


def pandas_read(request):
    tbl = request.args.get("table")
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return pd.read_sql(f"SELECT * FROM {tbl}", conn)


def pandas_read_query(request):
    name = request.form.get("name")
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return pd.read_sql_query("SELECT * FROM users WHERE name = '" + name + "'", conn)


def dataset_query(request):
    name = request.args.get("name")
    # ruleid: vygl.python.orm.raw-query-builder-injection
    return db.query("SELECT * FROM users WHERE name = '" + name + "'")


def safe_databases(request):
    name = request.args["name"]
    # ok: vygl.python.orm.raw-query-builder-injection
    return db.fetch_all(query="SELECT * FROM users WHERE name = :name", values={"name": name})


def safe_pandas(request):
    name = request.args.get("name")
    # ok: vygl.python.orm.raw-query-builder-injection
    return pd.read_sql("SELECT * FROM users WHERE name = %(n)s", conn, params={"n": name})


def render_note(email):
    # `email.body` is a mail object's body, not a queue Message payload. The old
    # rule sourced `$MSG.body` on any receiver; anchored to a message-object name
    # it does not, so this benign attribute read is not flagged.
    text = email.body
    # ok: vygl.python.orm.raw-query-builder-injection
    return db.query("SELECT * FROM logs WHERE note = '" + text + "'")


def peewee_execute_sql_bound(request):
    # The statement text is built without request data; the request value is
    # passed as a bound parameter.
    name = request.args.get("name")
    stmt = load_statement("users_by_name")
    # ok: vygl.python.orm.raw-query-builder-injection
    return db.execute_sql(stmt, (name,))
