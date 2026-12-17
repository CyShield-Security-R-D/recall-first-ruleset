# Semantic tests for vygl.python.flask.sql-injection (spec revision 1).
# Annotations: ruleid/ok = expected on every declared engine; ruleid(<engine>)/ok(<engine>)
# = engine-specific; todoruleid = known false negative; todook = known false positive.
# Both "todo" kinds are documented limitations in the spec, not relaxed assertions.
import sqlite3

import pandas as pd
from flask import Blueprint, Flask, request
from flask import request as req
from sqlalchemy import create_engine, text

app = Flask(__name__)
bp = Blueprint("bp", __name__)
db = sqlite3.connect(":memory:")
engine = create_engine("sqlite://")
QUERY = "SELECT * FROM users WHERE id = ?"


@app.route("/fstring")
def fstring():
    uid = request.args.get("id")
    # ruleid: vygl.python.flask.sql-injection
    db.execute(f"SELECT * FROM users WHERE id = {uid}")


@app.route("/format")
def format_():
    q = request.form["q"]
    sql = "SELECT * FROM t WHERE q = '{}'".format(q)
    # ruleid: vygl.python.flask.sql-injection
    db.execute(sql)


@bp.route("/async")
async def async_blueprint():
    name = request.args.get("n")
    # ruleid: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM t WHERE n = '%s'" % name)


@app.route("/alias")
def aliased_request():
    q = req.args.get("q")
    # ruleid: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM t WHERE q = '" + q + "'")


@app.route("/json")
def json_body():
    body = request.json
    # ruleid: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM t WHERE x = '%s'" % body.get("x"))


@app.route("/escaped")
def manual_escaping():
    uid = request.args.get("id")
    # ruleid: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM users WHERE id = '%s'" % uid.replace("'", "''"))


def run_lookup(value):
    # ruleid(opengrep): vygl.python.flask.sql-injection
    # ok(semgrep): vygl.python.flask.sql-injection
    return db.execute("SELECT * FROM t WHERE v = '" + value + "'")


@app.route("/delegated")
def delegated():
    return run_lookup(request.args["v"])


@app.route("/const-param")
def parameterized_constant():
    uid = request.args.get("id")
    # ok: vygl.python.flask.sql-injection
    db.execute(QUERY, (uid,))


@app.route("/local-param")
def parameterized_local():
    uid = request.args.get("id")
    q = "SELECT * FROM users WHERE id = ?"
    # ok: vygl.python.flask.sql-injection
    db.execute(q, (uid,))


@app.route("/text-bind")
def text_bindparams():
    uid = request.args.get("id")
    stmt = text("SELECT * FROM users WHERE id = :id")
    with engine.connect() as conn:
        # todook: vygl.python.flask.sql-injection
        return conn.execute(stmt, {"id": uid}).fetchall()


@app.route("/int")
def int_coerced():
    uid = int(request.args.get("id"))
    # todook: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM users WHERE id = " + str(uid))


@app.route("/sort")
def allowlisted_sort():
    col = request.args.get("sort")
    if col not in ("name", "id"):
        col = "id"
    # todook: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM t ORDER BY " + col)


SORT_COLUMNS = {"name": "name", "id": "id"}


@app.route("/sort-map")
def mapped_sort():
    column = SORT_COLUMNS.get(request.args.get("sort"), "id")
    # ok(opengrep): vygl.python.flask.sql-injection
    # todook(semgrep): vygl.python.flask.sql-injection
    db.execute("SELECT * FROM t ORDER BY " + column)


@app.route("/args-object")
def args_object():
    params = request.args
    # todoruleid: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM t WHERE x = '" + params.get("x") + "'")


@app.route("/getlist")
def getlist():
    ids = request.args.getlist("id")
    # todoruleid: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM t WHERE id IN (" + ",".join(ids) + ")")


@app.route("/user/<name>")
def route_param(name):
    # todoruleid: vygl.python.flask.sql-injection
    db.execute("SELECT * FROM t WHERE n = '" + name + "'")


@app.route("/pandas")
def pandas_read_sql():
    q = request.args.get("q")
    # todoruleid: vygl.python.flask.sql-injection
    return pd.read_sql("SELECT * FROM t WHERE q = '" + q + "'", db)


@app.route("/unrelated")
def unrelated():
    # ok: vygl.python.flask.sql-injection
    db.execute("SELECT count(*) FROM t")
    label = request.args.get("label")
    # ok: vygl.python.flask.sql-injection
    return f"<p>{label}</p>"
