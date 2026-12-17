import { sql } from 'drizzle-orm';

declare const db: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("SELECT * FROM users WHERE name = '" + name + "'"));
}

export async function bad2(req: any, res: any) {
  const filter = req.query.filter;
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  return db.all(sql.raw(`SELECT * FROM products WHERE ${filter}`));
}

export async function bad3(req: any, res: any) {
  const col = req.query.sortBy;
  // ruleid: vygl.typescript.drizzle.sql-raw-injection
  const fragment = sql.raw(col);
  return db.execute(fragment);
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.drizzle.sql-raw-injection
  const id = Number(req.query.id);
  return db.execute(sql`SELECT * FROM users WHERE id = ${id}`);
}

export async function ok2() {
  // ok: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("SELECT COUNT(*) FROM users"));
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.region` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.drizzle.sql-raw-injection
  return db.execute(sql.raw("SELECT * FROM t WHERE region = '" + cfg.query.region + "'"));
}
