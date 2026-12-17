// A node-postgres-shaped pool backed by node:sqlite, recording every statement text.
import { DatabaseSync } from "node:sqlite";

export function sqlitePool() {
  const db = new DatabaseSync(":memory:");
  db.exec(
    "CREATE TABLE users (id INTEGER, name TEXT, role TEXT);" +
      "INSERT INTO users VALUES (1, 'carol', 'admin'), (2, 'alice', 'user'), (3, 'bob', 'auditor');" +
      "CREATE TABLE secrets (token TEXT); INSERT INTO secrets VALUES ('s3cr3t-token');",
  );
  const statements: string[] = [];
  return {
    statements,
    async query(text: string, values: unknown[] = []) {
      statements.push(text);
      const rows = db.prepare(text.replace(/\$(\d+)/g, "?$1")).all(...(values as any[]));
      return { rows: rows.map((r: any) => ({ ...r })) };
    },
  };
}

export function fakeRes() {
  const out: { body?: unknown; status?: number } = {};
  return {
    out,
    json(v: unknown) { out.body = v; return this; },
    status(c: number) { out.status = c; return this; },
  };
}
