"""Repair example for vygl.python.flask.sql-injection -- VULNERABLE version.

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
        name = request.args.get("name", "")
        cur = conn.cursor()
        cur.execute("SELECT id, name, role FROM users WHERE name = '" + name + "'")
        return jsonify(rows(cur))

    @app.route("/users/sorted")
    def list_users():
        order = request.args.get("order", "name")
        cur = conn.cursor()
        cur.execute("SELECT id, name, role FROM users ORDER BY " + order)
        return jsonify(rows(cur))

    return app
