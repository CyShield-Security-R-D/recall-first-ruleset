// Semantic tests for vygl.typescript.pathtraversal.express-path-traversal (revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import express, { Request, Response } from "express";
import * as fs from "fs";
import * as path from "path";

const app = express();
const BASE = path.resolve("/srv/app/files");

app.get("/read", (req: Request, res: Response) => {
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  const p = path.join(BASE, String(req.query.file));
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  res.send(fs.readFileSync(p, "utf8"));
});

app.get("/download", (req, res) => {
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  res.download(req.query.file as string);
});

app.post("/upload", async (req, res) => {
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  await fs.promises.writeFile(BASE + "/" + req.body.name, req.body.content);
  res.sendStatus(201);
});

app.get("/basename", (req, res) => {
  const name = path.basename(String(req.query.file));
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  res.send(fs.readFileSync(BASE + "/" + name));
});

app.get("/root-option", (req, res) => {
  // todook: vygl.typescript.pathtraversal.express-path-traversal
  res.sendFile(String(req.params.name), { root: BASE });
});

app.get("/contained", (req, res) => {
  // todook: vygl.typescript.pathtraversal.express-path-traversal
  const full = path.resolve(BASE, String(req.query.file));
  if (!full.startsWith(BASE + path.sep)) return res.sendStatus(403);
  // todook: vygl.typescript.pathtraversal.express-path-traversal
  res.send(fs.readFileSync(full));
});

function readReport(req: Request, res: Response) {
  const name = req.params.name;
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal
  res.send(fs.readFileSync(`${BASE}/reports/${name}`));
}
app.get("/reports/:name", readReport);

app.get("/static", (_req, res) => {
  // ok: vygl.typescript.pathtraversal.express-path-traversal
  res.send(fs.readFileSync(path.join(BASE, "index.html")));
});
