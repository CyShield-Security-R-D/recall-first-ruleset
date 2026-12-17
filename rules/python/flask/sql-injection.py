import sqlite3

from flask import Flask, request
from sqlalchemy import create_engine, text, literal_column

app = Flask(__name__)
db = sqlite3.connect("app.db", check_same_thread=False)
engine = create_engine("sqlite:///app.db")


@app.route("/user")
def get_user():
    uid = request.args.get("id")
    cur = db.cursor()
    # ruleid: vygl.python.flask.sql-injection
    cur.execute("SELECT * FROM users WHERE id = '" + uid + "'")
    return str(cur.fetchall())


@app.route("/search")
def search():
    term = request.args.get("q")
    with engine.connect() as conn:
        # ruleid: vygl.python.flask.sql-injection
        result = conn.execute(text("SELECT * FROM items WHERE name = '%s'" % term))
        return str(result.fetchall())


@app.route("/lookup")
def lookup():
    name = request.get_json()["name"]
    with engine.connect() as conn:
        # ruleid: vygl.python.flask.sql-injection
        result = conn.execute(text(f"SELECT * FROM accounts WHERE name = '{name}'"))
        return str(result.fetchall())


@app.route("/by-cookie")
def by_cookie():
    role = request.cookies.get("role")
    cur = db.cursor()
    query = "SELECT * FROM users WHERE role = '" + role + "'"
    # ruleid: vygl.python.flask.sql-injection
    cur.execute(query)
    return str(cur.fetchall())


@app.route("/header")
def by_header():
    h = request.headers["X-Tenant"]
    cur = db.cursor()
    # ruleid: vygl.python.flask.sql-injection
    cur.executemany("SELECT * FROM t WHERE tenant = '" + h + "'", rows)
    return str(cur.fetchall())


@app.route("/script")
def script_route():
    name = request.values["name"]
    cur = db.cursor()
    # ruleid: vygl.python.flask.sql-injection
    cur.executescript(f"DELETE FROM users WHERE name = '{name}'")
    return "ok"


@app.route("/proc")
def proc_route():
    pname = request.args["proc"]
    cur = db.cursor()
    # ruleid: vygl.python.flask.sql-injection
    cur.callproc("sp_" + pname, [])
    return "ok"


@app.route("/driver")
def driver_route():
    q = request.args.get("q")
    with engine.connect() as conn:
        # ruleid: vygl.python.flask.sql-injection
        conn.exec_driver_sql("SELECT * FROM t WHERE q = '" + q + "'")
    return "ok"


@app.route("/litcol")
def litcol_route():
    col = request.args.get("col")
    # ruleid: vygl.python.flask.sql-injection
    c = literal_column(f"{col}")
    return str(c)


@app.route("/safe-user")
def safe_user():
    uid = request.args.get("id")
    cur = db.cursor()
    # ok: vygl.python.flask.sql-injection
    cur.execute("SELECT * FROM users WHERE id = ?", (uid,))
    return str(cur.fetchall())


@app.route("/safe-text")
def safe_text():
    uid = request.args.get("id")
    cur = db.cursor()
    # ok: vygl.python.flask.sql-injection
    cur.executemany("SELECT * FROM users WHERE id = ?", [(uid,)])
    return "ok"


# URL captures arrive as view-function parameters.
@app.route("/by-name/<name>/detail")
def by_captured_name(name):
    # ruleid: vygl.python.flask.sql-injection
    db.cursor().execute("SELECT * FROM runs WHERE id = '%s'" % name)


@app.route("/by-id/<int:item_id>")
def by_integer_capture(item_id):
    # An int converter only admits digits.
    # ok: vygl.python.flask.sql-injection
    db.cursor().execute("SELECT * FROM runs WHERE id = '%s'" % str(item_id))


def plain_helper(name):
    # Not a route handler: the parameter is not a URL capture.
    # ok: vygl.python.flask.sql-injection
    db.cursor().execute("SELECT * FROM runs WHERE id = '%s'" % name)


import pandas as pd


@app.route("/workflow/<workflow_id>/tasks")
def workflow_tasks(workflow_id):
    query = "SELECT task_id FROM task WHERE run_id = '%s'" % workflow_id
    # ruleid: vygl.python.flask.sql-injection
    return pd.read_sql_query(query, engine).to_json()


@app.route("/workflow/<workflow_id>/tasks-bound")
def workflow_tasks_bound(workflow_id):
    query = "SELECT task_id FROM task WHERE run_id = :run_id"
    # The statement is constant; the captured value is passed as a bound parameter.
    # ok: vygl.python.flask.sql-injection
    return pd.read_sql_query(text(query), engine, params={"run_id": workflow_id}).to_json()


@app.route("/user-bound")
def get_user_bound_parameter():
    # The statement text is built without request data; the request value is
    # passed as a bound parameter, which the driver never interprets as SQL.
    uid = request.args.get("id")
    cur = db.cursor()
    stmt = load_statement("user_by_id")
    # ok: vygl.python.flask.sql-injection
    cur.execute(stmt, (uid,))
    return str(cur.fetchall())
