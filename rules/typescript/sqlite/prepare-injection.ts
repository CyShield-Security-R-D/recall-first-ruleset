import Database from 'better-sqlite3';

declare const db: any;

export function bad_prepare1(req: any) {
  const name = req.body.name;
  // ruleid: vygl.typescript.sqlite.prepare-injection
  return db.prepare(`SELECT * FROM users WHERE name = '${name}'`).get();
}

export function bad_prepare2(req: any) {
  // ruleid: vygl.typescript.sqlite.prepare-injection
  return db.prepare("DELETE FROM logs WHERE ip = '" + req.body.ip + "'").run();
}

export function ok_prepare1(req: any) {
  // ok: vygl.typescript.sqlite.prepare-injection
  const id = Number(req.body.id);
  const stmt = db.prepare("SELECT * FROM users WHERE id = ?");
  return stmt.get(id);
}

export function ok_prepare2() {
  // ok: vygl.typescript.sqlite.prepare-injection
  return db.prepare("SELECT COUNT(*) FROM users").all();
}
