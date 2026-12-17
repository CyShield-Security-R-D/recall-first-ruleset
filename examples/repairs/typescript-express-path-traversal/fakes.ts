// Temporary tree: base/ holds servable files; secret.txt sits beside it.
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

export function tree() {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), "vygl-pt-"));
  const base = path.join(root, "base");
  fs.mkdirSync(path.join(base, "guides"), { recursive: true });
  fs.writeFileSync(path.join(base, "readme.txt"), "public readme");
  fs.writeFileSync(path.join(base, "guides", "setup.txt"), "setup guide");
  fs.writeFileSync(path.join(root, "secret.txt"), "TOP-SECRET");
  return { root, base };
}

export function fakeRes() {
  const out: { body?: unknown; status?: number } = { status: 200 };
  return {
    out,
    send(v: unknown) { out.body = v; return this; },
    status(c: number) { out.status = c; return this; },
  };
}
