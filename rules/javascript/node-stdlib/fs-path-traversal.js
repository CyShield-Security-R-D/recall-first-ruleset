const fs = require("fs");
const path = require("path");
const express = require("express");
const app = express();

const BASE = "/srv/files";

// --- readFile / readFileSync ---
app.get("/download", (req, res) => {
  const name = req.query.file;
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(path.join(BASE, name), (err, data) => res.end(data));
});

app.get("/view/:doc", (req, res) => {
  const doc = req.params.doc;
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  const content = fs.readFileSync(BASE + "/" + doc);
  res.end(content);
});

// --- writeFile / writeFileSync ---
app.post("/save", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.writeFileSync(req.body.target, req.body.content);
  res.end("saved");
});

// --- appendFile ---
app.post("/append", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.appendFile(path.join(BASE, req.body.filename), req.body.data, () =>
    res.end("appended")
  );
});

// --- open ---
app.get("/open", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.open(path.join(BASE, req.query.file), "r", (err, fd) => res.end("ok"));
});

// --- createReadStream ---
app.get("/stream", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.createReadStream(path.join(BASE, req.query.file)).pipe(res);
});

// --- createWriteStream ---
app.post("/upload", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  const ws = fs.createWriteStream(path.join(BASE, req.body.filename));
  req.pipe(ws);
  res.end("written");
});

// --- readdir ---
app.get("/list", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  const entries = fs.readdirSync(path.join(BASE, req.query.dir));
  res.json(entries);
});

// --- unlink ---
app.delete("/delete", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.unlink(path.join(BASE, req.query.file), () => res.end("deleted"));
});

// --- rm (recursive) ---
app.delete("/rmdir", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.rmSync(path.join(BASE, req.body.dir), { recursive: true });
  res.end("removed");
});

// --- copyFile ---
app.post("/copy", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.copyFile(
    path.join(BASE, req.body.src),
    path.join(BASE, req.body.dst),
    () => res.end("copied")
  );
});

// --- rename ---
app.post("/rename", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.renameSync(path.join(BASE, req.body.oldName), path.join(BASE, req.body.newName));
  res.end("renamed");
});

// --- stat ---
app.get("/stat", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.stat(path.join(BASE, req.query.file), (err, st) => res.json(st));
});

// --- access ---
app.get("/exists", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.accessSync(path.join(BASE, req.query.file), fs.constants.R_OK);
  res.end("exists");
});

// --- realpath ---
app.get("/realpath", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.realpath(path.join(BASE, req.query.file), (err, p) => res.end(p));
});

// --- chmod ---
app.post("/chmod", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.chmodSync(path.join(BASE, req.body.file), 0o644);
  res.end("ok");
});

// --- mkdir ---
app.post("/mkdir", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.mkdirSync(path.join(BASE, req.body.dir), { recursive: true });
  res.end("created");
});

// --- fs.promises ---
app.get("/async-read", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  const data = await fs.promises.readFile(path.join(BASE, req.query.file));
  res.end(data);
});

app.delete("/async-rm", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  await fs.promises.rm(path.join(BASE, req.body.target), { recursive: true });
  res.end("removed");
});

// --- from headers ---
app.get("/from-header", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(path.join(BASE, req.headers["x-file-name"]), (e, d) => res.end(d));
});

// --- process.argv (CLI) ---
const cliFile = process.argv[2];
// ruleid: vygl.javascript.node-stdlib.fs-path-traversal
fs.readFileSync(path.join(BASE, cliFile));

// --- safe variants ---
app.get("/safe-download", (req, res) => {
  const name = path.basename(req.query.file);
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(path.join(BASE, name), (err, data) => res.end(data));
});

app.get("/safe-static", (req, res) => {
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(path.join(BASE, "index.html"), (err, data) => res.end(data));
});

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.fs-path-traversal
fs.readFileSync(path.join(BASE, settings.query.file));

module.exports = app;
