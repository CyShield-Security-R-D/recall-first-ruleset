// Repair example for vygl.typescript.pathtraversal.express-path-traversal -- REPAIRED.
// path-traversal#contain-in-base: resolve against the canonical base, refuse anything
// outside it (including through symlinks), then read the checked path.
import * as fs from "node:fs";
import * as path from "node:path";

export function makeHandler(base: string) {
  const root = fs.realpathSync(base);
  return (req: any, res: any) => {
    const candidate = path.resolve(root, String(req.query.file));
    if (!candidate.startsWith(root + path.sep) || !fs.existsSync(candidate)) {
      return res.status(404).send("not found");
    }
    const real = fs.realpathSync(candidate);
    if (!real.startsWith(root + path.sep) || !fs.statSync(real).isFile()) {
      return res.status(404).send("not found");
    }
    res.send(fs.readFileSync(real, "utf8"));
  };
}
