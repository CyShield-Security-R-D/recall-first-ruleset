import mysql from 'mysql';
import mysql2 from 'mysql2/promise';

declare const connection: any;
declare const pool: any;
declare const conn2: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.mysql.query-injection
  return connection.query("SELECT * FROM users WHERE name = '" + req.body.name + "'");
}

export async function bad2(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.mysql.query-injection
  return connection.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.mysql.query-injection
  return pool.query("DELETE FROM sessions WHERE token = '" + req.headers.authorization + "'");
}

export async function bad4(req: any, res: any) {
  // ruleid: vygl.typescript.mysql.query-injection
  return conn2.execute(`SELECT * FROM items WHERE slug = '${req.params.slug}'`);
}

export async function bad5(req: any, res: any) {
  // ruleid: vygl.typescript.mysql.query-injection
  return pool.execute("UPDATE t SET col = " + req.body.value);
}

export async function bad6(req: any, res: any) {
  const sortCol = req.query.sortBy;
  // ruleid: vygl.typescript.mysql.query-injection
  return pool.query("SELECT * FROM products ORDER BY " + sortCol);
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.mysql.query-injection
  return connection.query("SELECT * FROM users WHERE id = ?", [req.body.id]);
}

export async function ok2(req: any, res: any) {
  // ok: vygl.typescript.mysql.query-injection
  const id = Number(req.query.id);
  return pool.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function ok3() {
  // ok: vygl.typescript.mysql.query-injection
  return connection.query("SELECT COUNT(*) FROM users");
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.body.name` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.mysql.query-injection
  return pool.query("SELECT * FROM users WHERE name = '" + cfg.body.name + "'");
}
