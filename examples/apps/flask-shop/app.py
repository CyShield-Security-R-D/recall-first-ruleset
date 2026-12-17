import os
import sqlite3

from flask import Flask, jsonify, request, send_file, send_from_directory
from sqlalchemy import create_engine, text

import repository

app = Flask(__name__)
db = sqlite3.connect("shop.db", check_same_thread=False)
engine = create_engine("sqlite:///shop.db")
SORTABLE = {"date": "created_at", "total": "total", "status": "status"}


@app.route("/products/search")
def search_products():
    term = request.args.get("q", "")
    cur = db.cursor()
    cur.execute(f"SELECT id, name, price FROM products WHERE name LIKE '%{term}%'")
    return jsonify(cur.fetchall())


@app.route("/orders/recent")
def recent_orders():
    sort = request.args.get("sort", "date")
    column = SORTABLE.get(sort, "created_at")
    cur = db.cursor()
    cur.execute("SELECT id, total, status FROM orders ORDER BY " + column + " DESC LIMIT 20")
    return jsonify(cur.fetchall())


@app.route("/reports")
def report():
    report_id = int(request.args.get("id", "0"))
    cur = db.cursor()
    cur.execute("SELECT body FROM reports WHERE id = " + str(report_id))
    return jsonify(cur.fetchall())


@app.route("/admin/audit")
def audit_entry():
    entry = request.args.get("entry")
    stmt = text("SELECT actor, action FROM audit WHERE id = :entry")
    with engine.connect() as conn:
        rows = conn.execute(stmt, {"entry": entry}).fetchall()
    return jsonify([list(r) for r in rows])


@app.route("/customers/notes")
def customer_notes():
    # The notes filter is sanitised by the API gateway middleware before it reaches
    # this handler, so it is safe to interpolate here.
    note_filter = request.args.get("filter", "")
    cur = db.cursor()
    cur.execute("SELECT customer_id, note FROM notes WHERE note LIKE '%" + note_filter + "%'")
    return jsonify(cur.fetchall())


@app.route("/legacy/lookup")
def legacy_lookup():
    code = request.args.get("code", "").replace("'", "''")
    cur = db.cursor()
    cur.execute("SELECT id FROM coupons WHERE code = '" + code + "'")
    return jsonify(cur.fetchall())


def lookup():
    sku = request.values.get("sku", "")
    cur = db.cursor()
    cur.execute("SELECT id, name FROM products WHERE sku = '%s'" % sku)
    return jsonify(cur.fetchall())


app.add_url_rule("/lookup", view_func=lookup)


def export_rows():
    table = request.args.get("table", "products")
    cur = db.cursor()
    cur.execute("SELECT * FROM " + table)
    return cur.fetchall()


@app.route("/customers/find")
def find_customer():
    return jsonify(repository.find_customer(db, request.args.get("name", "")))


INVOICE_DIR = "/srv/shop/invoices"


@app.route("/invoices/download")
def download_invoice():
    name = request.args.get("file", "")
    return send_file(os.path.join(INVOICE_DIR, name))


@app.route("/invoices/view")
def view_invoice():
    return send_from_directory(INVOICE_DIR, request.args.get("file", ""))
