import os
import sys
import sqlite3


def from_cli():
    name = sys.argv[1]
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # ruleid: vygl.python.sql.dbapi-execute-injection
    cur.execute("SELECT * FROM users WHERE name = '" + name + "'")


def from_input():
    uid = input("id: ")
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # ruleid: vygl.python.sql.dbapi-execute-injection
    cur.execute(f"SELECT * FROM users WHERE id = {uid}")


def from_env():
    tenant = os.environ["TENANT"]
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # ruleid: vygl.python.sql.dbapi-execute-injection
    cur.executemany("DELETE FROM t WHERE tenant = '%s'" % tenant, [])


def from_getenv():
    role = os.getenv("ROLE")
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # ruleid: vygl.python.sql.dbapi-execute-injection
    cur.executescript("DELETE FROM roles WHERE r = '" + role + "'")


def from_stdin():
    proc = sys.stdin.readline()
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # ruleid: vygl.python.sql.dbapi-execute-injection
    cur.callproc("sp_" + proc, [])


def from_task(message):
    payload = message.body
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # ruleid: vygl.python.sql.dbapi-execute-injection
    cur.execute("UPDATE jobs SET state = '{}'".format(payload))


def asyncpg_fetch():
    uid = sys.argv[1]
    # ruleid: vygl.python.sql.dbapi-execute-injection
    return conn.fetch("SELECT * FROM users WHERE id = " + uid)


def asyncpg_fetchrow():
    uid = os.environ["UID"]
    # ruleid: vygl.python.sql.dbapi-execute-injection
    return conn.fetchrow(f"SELECT * FROM users WHERE id = {uid}")


def asyncpg_fetchval():
    name = input("name: ")
    # ruleid: vygl.python.sql.dbapi-execute-injection
    return conn.fetchval("SELECT id FROM users WHERE name = '%s'" % name)


def safe_param():
    name = sys.argv[1]
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # ok: vygl.python.sql.dbapi-execute-injection
    cur.execute("SELECT * FROM users WHERE name = ?", (name,))


def safe_named():
    name = os.environ["NAME"]
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # ok: vygl.python.sql.dbapi-execute-injection
    cur.execute("SELECT * FROM users WHERE name = :n", {"n": name})


def safe_asyncpg():
    uid = sys.argv[1]
    # ok: vygl.python.sql.dbapi-execute-injection
    return conn.fetch("SELECT * FROM users WHERE id = $1", uid)


def safe_constant_identifier():
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    # `settings.TABLE` is a config attribute, not user input. The deleted
    # `$NS.$ATTR` source flagged every attribute access; this benign identifier
    # interpolation must not be flagged now.
    table = settings.TABLE
    # ok: vygl.python.sql.dbapi-execute-injection
    cur.execute("SELECT * FROM " + table)


def bound_parameter_from_cli():
    # The statement text is built without external data; the external value
    # is passed as a bound parameter.
    name = sys.argv[1]
    con = sqlite3.connect("app.db")
    cur = con.cursor()
    stmt = load_statement("users_by_name")
    # ok: vygl.python.sql.dbapi-execute-injection
    cur.execute(stmt, (name,))
