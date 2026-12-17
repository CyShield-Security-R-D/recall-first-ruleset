import pgPromise from 'pg-promise';

declare const db: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.pg-promise.query-injection
  return db.any("SELECT * FROM users WHERE name = '" + name + "'");
}

export async function bad2(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.pg-promise.query-injection
  return db.one(`SELECT * FROM users WHERE id = ${id}`);
}

export async function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.pg-promise.query-injection
  return db.none("DELETE FROM sessions WHERE token = '" + req.headers.authorization + "'");
}

export async function bad4(req: any, res: any) {
  const filter = req.query.filter;
  // ruleid: vygl.typescript.pg-promise.query-injection
  return db.many(`SELECT * FROM products WHERE ${filter}`);
}

export async function bad5(req: any, res: any) {
  const col = req.query.orderBy;
  // ruleid: vygl.typescript.pg-promise.query-injection
  return db.result("SELECT * FROM orders ORDER BY " + col);
}

export async function bad6(req: any, res: any) {
  const slug = req.params.slug;
  // ruleid: vygl.typescript.pg-promise.query-injection
  return db.manyOrNone(`SELECT * FROM posts WHERE slug = '${slug}'`);
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.pg-promise.query-injection
  return db.any("SELECT * FROM users WHERE id = $1", [req.body.id]);
}

export async function ok2(req: any, res: any) {
  const id = parseInt(req.query.id, 10);
  // ok: vygl.typescript.pg-promise.query-injection
  return db.one(`SELECT * FROM users WHERE id = ${id}`);
}

export async function ok3() {
  // ok: vygl.typescript.pg-promise.query-injection
  return db.any("SELECT COUNT(*) FROM users");
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.filter` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.pg-promise.query-injection
  return db.any(`SELECT * FROM products WHERE ${cfg.query.filter}`);
}
