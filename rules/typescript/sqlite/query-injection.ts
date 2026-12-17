import Database from 'better-sqlite3';
import sqlite3 from 'sqlite3';

declare const db: any;

export function bad1(req: any) {
  // ruleid: vygl.typescript.sqlite.query-injection
  db.run("DELETE FROM sessions WHERE token = '" + req.body.token + "'");
}

export function bad2(req: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.sqlite.query-injection
  return db.get(`SELECT * FROM users WHERE id = ${id}`);
}

export function bad3(req: any) {
  // ruleid: vygl.typescript.sqlite.query-injection
  return db.all("SELECT * FROM products WHERE category = '" + req.params.cat + "'");
}

export function bad4(req: any) {
  const q = req.query.q;
  // ruleid: vygl.typescript.sqlite.query-injection
  db.exec("UPDATE config SET value = '" + q + "' WHERE key = 'theme'");
}

export function ok1(req: any) {
  // ok: vygl.typescript.sqlite.query-injection
  db.run("DELETE FROM sessions WHERE token = ?", [req.body.token]);
}

export function ok2() {
  // ok: vygl.typescript.sqlite.query-injection
  return db.all("SELECT COUNT(*) FROM users");
}

export function ok3(req: any) {
  // ok: vygl.typescript.sqlite.query-injection
  const id = Number(req.query.id);
  return db.get("SELECT * FROM users WHERE id = ?", [id]);
}

declare const sessionDb: any;

export function keyValueLookalike(req: any) {
  // A key built by concatenation on a key-value handle is not a SQL statement.
  // ok: vygl.typescript.sqlite.query-injection
  sessionDb.get("user:" + req.params.id);
  // ok: vygl.typescript.sqlite.query-injection
  return sessionDb.get(`session:${req.params.id}`);
}

export function bad5(req: any) {
  // ruleid: vygl.typescript.sqlite.query-injection
  return db.all("SELECT * FROM logs ORDER BY " + req.query.sort);
}

export function bad6(req: any, baseQuery: string) {
  // A fragment appended to a statement held in a variable is still SQL.
  // ruleid: vygl.typescript.sqlite.query-injection
  return db.all(baseQuery + " AND name = '" + req.query.name + "'");
}

export function bad7(req: any) {
  // `.exec/.run/.all/.each` are statement APIs whatever the fragment looks like.
  // ruleid: vygl.typescript.sqlite.query-injection
  db.exec(req.body.script + ";");
  const filter = " AND owner = '";
  // ruleid: vygl.typescript.sqlite.query-injection
  db.run(filter + req.query.owner + "'");
}
