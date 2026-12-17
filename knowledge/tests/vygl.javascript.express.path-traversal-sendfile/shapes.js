// Semantic tests for vygl.javascript.express.path-traversal-sendfile (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const BASE = path.resolve(__dirname, "files");

function sanitize(name) {
  return name; // named like a sanitizer, does nothing
}

app.get("/file", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, req.query.name));
});

app.get("/download/:name", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.download(BASE + "/" + req.params.name);
});

app.post("/save", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.writeFileSync(path.join(BASE, req.body.name), req.body.content);
  res.sendStatus(201);
});

app.get("/basename", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, path.basename(req.query.name)));
});

app.get("/root", (req, res) => {
  // todook: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(req.query.name, { root: BASE });
});

app.get("/contained", (req, res) => {
  const full = path.resolve(BASE, String(req.query.name));
  if (!full.startsWith(BASE + path.sep)) return res.sendStatus(403);
  // todook: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(full);
});

app.get("/misleading", (req, res) => {
  // todoruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, sanitize(req.query.name)));
});

app.get("/static", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, "index.html"));
});
