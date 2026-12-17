import sql from 'mssql';

declare const request: any;

// ---- TRUE POSITIVES ----

export async function bad1(req: any, res: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.mssql.query-injection
  return request.query("SELECT * FROM users WHERE name = '" + name + "'");
}

export async function bad2(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.mssql.query-injection
  return request.query(`SELECT * FROM orders WHERE id = ${id}`);
}

export async function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.mssql.query-injection
  return request.batch("UPDATE t SET col = '" + req.body.val + "'");
}

export async function bad4(req: any, res: any) {
  const filter = req.headers['x-filter'];
  // ruleid: vygl.typescript.mssql.query-injection
  return request.query("SELECT * FROM products WHERE " + filter);
}

// ---- TRUE NEGATIVES ----

export async function ok1(req: any, res: any) {
  // ok: vygl.typescript.mssql.query-injection
  request.input('name', sql.VarChar, req.body.name);
  return request.query("SELECT * FROM users WHERE name = @name");
}

export async function ok2() {
  // ok: vygl.typescript.mssql.query-injection
  return request.query("SELECT COUNT(*) FROM users");
}

export async function ok3(req: any, res: any) {
  const id = Number(req.query.id);
  // ok: vygl.typescript.mssql.query-injection
  return request.query(`SELECT * FROM users WHERE id = ${id}`);
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.query.filter` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.mssql.query-injection
  return request.query("SELECT * FROM products WHERE " + cfg.query.filter);
}
