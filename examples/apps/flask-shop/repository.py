"""Data access helpers (another module: invisible to the intra-file rule)."""


def find_customer(conn, name):
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM customers WHERE name = '" + name + "'")
    return cur.fetchall()
