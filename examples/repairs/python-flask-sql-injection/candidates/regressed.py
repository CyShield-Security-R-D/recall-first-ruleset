"""Repair example for vygl.python.flask.sql-injection -- REGRESSED candidate: secure, but it ignores the
requested sort order, so behaviour is not preserved.

find_user: the name is passed as a bound parameter (sql-injection#bind-parameters).
list_users: the sort column is chosen from a server-side mapping and unknown values
are rejected (sql-injection#allowlist-identifier). The rule cannot see the mapping,
so it still reports list_users: the alert is not the measure of this repair.
"""
import sqlite3

from flask import Flask, jsonify, request

COLUMNS = ("id", "name", "role")
SORT_COLUMNS = {"id": "id", "name": "name", "role": "role"}


def create_app(conn: sqlite3.Connection) -> Flask:
    app = Flask(__name__)

    def rows(cur):
        return [dict(zip(COLUMNS, r)) for r in cur.fetchall()]

    @app.route("/users")
    def find_user():
        name = request.args.get("name", "")
        cur = conn.cursor()
        cur.execute("SELECT id, name, role FROM users WHERE name = ?", (name,))
        return jsonify(rows(cur))

    @app.route("/users/sorted")
    def list_users():
        cur = conn.cursor()
        cur.execute("SELECT id, name, role FROM users ORDER BY id")
        return jsonify(rows(cur))

    return app
