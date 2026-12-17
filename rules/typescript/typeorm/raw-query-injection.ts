import { DataSource } from "typeorm";

declare const dataSource: any;
declare const manager: any;
declare const repo: any;
declare const queryRunner: any;

export async function bad1(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.raw-query-injection
  return dataSource.query("SELECT * FROM users WHERE name = '" + req.body.name + "'");
}

export async function bad2(req: any, res: any) {
  const id = req.query.id;
  // ruleid: vygl.typescript.typeorm.raw-query-injection
  return manager.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function bad3(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.raw-query-injection
  return repo.query(`DELETE FROM logs WHERE ip = '${req.headers.xff}'`);
}

export async function bad4(req: any, res: any) {
  // ruleid: vygl.typescript.typeorm.raw-query-injection
  return queryRunner.query("UPDATE t SET v = " + req.params.v);
}

export async function ok1(id: number) {
  // ok: vygl.typescript.typeorm.raw-query-injection
  return dataSource.query("SELECT * FROM users WHERE id = $1", [id]);
}

export async function ok2(req: any, res: any) {
  const id = parseInt(req.query.id, 10);
  // ok: vygl.typescript.typeorm.raw-query-injection
  return manager.query(`SELECT * FROM users WHERE id = ${id}`);
}

export async function ok3() {
  // ok: vygl.typescript.typeorm.raw-query-injection
  return repo.query("SELECT COUNT(*) FROM users");
}

// ---- ANCHORED-SOURCE REGRESSIONS ----

declare const cfg: any;

// Source-shaped member on a non-request object outside any handler: the old
// unanchored rule treated `cfg.params.v` as tainted request data.
export async function okNotARequest() {
  // ok: vygl.typescript.typeorm.raw-query-injection
  return dataSource.query("UPDATE t SET v = " + cfg.params.v);
}
