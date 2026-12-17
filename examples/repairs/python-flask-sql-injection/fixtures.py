"""Shared test data for the example (not part of the candidate under test)."""
import sqlite3

USERS = [(1, "carol", "admin"), (2, "alice", "user"), (3, "bob", "auditor")]


def database() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.executescript(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, role TEXT);"
        "CREATE TABLE secrets (token TEXT);"
        "INSERT INTO secrets VALUES ('s3cr3t-token');")
    conn.executemany("INSERT INTO users VALUES (?, ?, ?)", USERS)
    conn.commit()
    return conn
