// Repair example for vygl.typescript.pathtraversal.express-path-traversal -- VULNERABLE.
// Serves files from a base directory; the requested name is joined onto it.
import * as fs from "node:fs";
import * as path from "node:path";

export function makeHandler(base: string) {
  return (req: any, res: any) => {
    const file = path.join(base, String(req.query.file));
    if (!fs.existsSync(file) || !fs.statSync(file).isFile()) {
      return res.status(404).send("not found");
    }
    res.send(fs.readFileSync(file, "utf8"));
  };
}
