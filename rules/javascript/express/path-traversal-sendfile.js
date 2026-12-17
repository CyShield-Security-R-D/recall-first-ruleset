const express = require("express");
const path = require("path");
const fs = require("fs");
const app = express();

const BASE = "/var/www/files";

// --- sendFile / download sinks ---
app.get("/file/:name", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, req.params.name));
});

app.get("/dl/:name", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.download(path.join(BASE, req.params.name));
});

// --- res.render with tainted view name ---
app.get("/view", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  res.render(req.query.template);
});

// --- fs read sinks ---
app.get("/read", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.readFile(req.query.path, "utf8", (e, data) => res.send(data));
});

app.get("/readSync/:doc", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  const data = fs.readFileSync(BASE + "/" + req.params.doc);
  res.end(data);
});

app.get("/stream", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.createReadStream(path.join(BASE, req.query.file)).pipe(res);
});

// --- fs write sinks ---
app.post("/write", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.writeFile(req.body.target, req.body.content, () => res.end("saved"));
});

app.post("/append", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.appendFileSync(path.join(BASE, req.body.filename), req.body.data);
  res.end("appended");
});

// --- fs metadata/delete sinks ---
app.delete("/remove", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.unlink(path.join(BASE, req.query.file), () => res.end("deleted"));
});

app.get("/stat", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.stat(path.join(BASE, req.query.file), (err, st) => res.json(st));
});

app.get("/mkdir", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.mkdirSync(path.join(BASE, req.body.dir), { recursive: true });
  res.end("created");
});

// --- fs.promises sinks ---
app.get("/pread", async (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  const data = await fs.promises.readFile(path.join(BASE, req.query.file));
  res.end(data);
});

app.delete("/prm", async (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  await fs.promises.rm(path.join(BASE, req.body.target), { recursive: true });
  res.end("removed");
});

// --- from headers ---
app.get("/from-header", (req, res) => {
  // ruleid: vygl.javascript.express.path-traversal-sendfile
  fs.readFile(path.join(BASE, req.headers["x-file-name"]), (e, d) => res.end(d));
});

// --- safe variants ---
app.get("/safe/:name", (req, res) => {
  const name = path.basename(req.params.name);
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(name, { root: BASE });
});

app.get("/safe-static", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(path.join(BASE, "index.html"));
});

app.get("/safe-render", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.render("dashboard");
});

app.get("/safe-sanitize/:name", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  res.sendFile(sanitize(req.params.name), { root: BASE });
});

app.get("/safe-num", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  fs.readFileSync(BASE + "/" + Number(req.query.id) + ".dat");
  res.end();
});

app.get("/safe-parseint", (req, res) => {
  // ok: vygl.javascript.express.path-traversal-sendfile
  fs.readFileSync(BASE + "/" + parseInt(req.query.id) + ".log");
  res.end();
});

// source-shaped access on a NON-request object, outside any handler:
// the old unanchored rule flagged this; the handler-anchored rule must not.
const cfg = loadConfig();
// ok: vygl.javascript.express.path-traversal-sendfile
fs.readFile(cfg.query.path, "utf8", () => {});

module.exports = app;
