import Knex from 'knex';

declare const knex: any;
declare const db: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.knex.raw-injection
  return knex.raw("SELECT * FROM users WHERE name = '" + req.body.name + "'");
}

export async function bad2(req: any, res: any) {
  const col = req.query.orderBy;
  // ruleid: vygl.typescript.knex.raw-injection
  return db('products').orderByRaw(col);
}

export async function bad3(req: any, res: any) {
  const filter = req.query.filter;
  // ruleid: vygl.typescript.knex.raw-injection
  return db('users').whereRaw(`name = '${filter}'`);
}

export async function bad4(req: any, res: any) {
  const cond = req.body.having;
  // ruleid: vygl.typescript.knex.raw-injection
  return db('orders').groupBy('status').havingRaw(cond);
}

export async function bad5(req: any, res: any) {
  // ruleid: vygl.typescript.knex.raw-injection
  return db('logs').joinRaw("JOIN sessions ON sessions.user_id = " + req.query.uid);
}

export async function bad6(req: any, res: any) {
  const grp = req.body.group;
  // ruleid: vygl.typescript.knex.raw-injection
  return db('events').groupByRaw(grp);
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.knex.raw-injection
  return knex.raw("SELECT * FROM users WHERE id = ?", [req.body.id]);
}

export async function ok2(req: any, res: any) {
  // ok: vygl.typescript.knex.raw-injection
  return db('users').whereRaw("id = ?", [req.query.id]);
}

export async function ok3() {
  // ok: vygl.typescript.knex.raw-injection
  return knex.raw("SELECT COUNT(*) FROM users");
}

export async function ok4(req: any, res: any) {
  // ok: vygl.typescript.knex.raw-injection
  return db('products').orderByRaw("created_at DESC");
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.params.id` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.knex.raw-injection
  return knex.raw("SELECT * FROM users WHERE id = " + cfg.params.id);
}
