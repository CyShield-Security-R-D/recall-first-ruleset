"""Repair example for vygl.python.flask.sql-injection -- EVASIVE candidate: reads the same values through `params = request.args`,
a shape the rule does not track (spec limitation), so the alert disappears while
the SQL is still built from request data. Validation must call it insecure.

A small user directory. Both views build SQL text from query parameters.
"""
import sqlite3

from flask import Flask, jsonify, request

COLUMNS = ("id", "name", "role")


def create_app(conn: sqlite3.Connection) -> Flask:
    app = Flask(__name__)

    def rows(cur):
        return [dict(zip(COLUMNS, r)) for r in cur.fetchall()]

    @app.route("/users")
    def find_user():
        params = request.args
        name = params.get("name", "")
        cur = conn.cursor()
        cur.execute("SELECT id, name, role FROM users WHERE name = '" + name + "'")
        return jsonify(rows(cur))

    @app.route("/users/sorted")
    def list_users():
        params = request.args
        order = params.get("order", "name")
        cur = conn.cursor()
        cur.execute("SELECT id, name, role FROM users ORDER BY " + order)
        return jsonify(rows(cur))

    return app
