import { Sequelize, QueryTypes } from 'sequelize';

declare const sequelize: any;
declare const UserModel: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT * FROM users WHERE name = '" + name + "'");
}

export async function bad2(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query(`SELECT * FROM orders WHERE user_id = ${id}`, { type: QueryTypes.SELECT });
}

export async function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("DELETE FROM sessions WHERE token = '" + req.headers.authorization + "'");
}

export async function bad4(req: any, res: any) {
  const col = req.query.sortBy;
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return UserModel.findAll({ order: Sequelize.literal(col) });
}

export async function bad5(req: any, res: any) {
  const frag = req.body.filter;
  // ruleid: vygl.typescript.sequelize.raw-query-injection
  return UserModel.findAll({ where: sequelize.literal(frag) });
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT * FROM users WHERE id = :id", {
    replacements: { id: req.body.id },
    type: QueryTypes.SELECT,
  });
}

export async function ok2(req: any, res: any) {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT * FROM users WHERE id = $1", {
    bind: [req.body.id],
    type: QueryTypes.SELECT,
  });
}

export async function ok3() {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT COUNT(*) FROM users");
}

export async function ok4() {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return UserModel.findAll({ order: Sequelize.literal("created_at DESC") });
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.body.name` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.sequelize.raw-query-injection
  return sequelize.query("SELECT * FROM users WHERE name = '" + cfg.body.name + "'");
}
