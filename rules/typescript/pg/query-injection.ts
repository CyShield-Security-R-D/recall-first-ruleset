import { Client, Pool } from 'pg';

declare const client: any;
declare const pool: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.pg.query-injection
  return client.query("SELECT * FROM users WHERE name = '" + req.body.name + "'");
}

export async function bad2(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.pg.query-injection
  return pool.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.pg.query-injection
  return client.query("SELECT * FROM orders WHERE status = '" + req.headers['x-status'] + "'");
}

export async function bad4(req: any, res: any) {
  const slug = req.params.slug;
  // ruleid: vygl.typescript.pg.query-injection
  return pool.query(`SELECT * FROM posts WHERE slug = '${slug}'`, []);
}

export async function bad5(req: any, res: any) {
  const col = req.query.orderBy;
  // ruleid: vygl.typescript.pg.query-injection
  return client.query("SELECT * FROM t ORDER BY " + col);
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.pg.query-injection
  return client.query("SELECT * FROM users WHERE id = $1", [req.body.id]);
}

export async function ok2(req: any, res: any) {
  const id = parseInt(req.query.id, 10);
  // ok: vygl.typescript.pg.query-injection
  return pool.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function ok3() {
  // ok: vygl.typescript.pg.query-injection
  return client.query("SELECT COUNT(*) FROM users");
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.region` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.pg.query-injection
  return client.query("SELECT * FROM t WHERE region = '" + cfg.query.region + "'");
}
