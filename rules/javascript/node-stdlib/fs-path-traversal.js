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
  // (the finding is now reported on each tainted path argument, not on the call line)
  fs.copyFile(
    // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
    path.join(BASE, req.body.src),
    // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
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
// The operator of a command-line tool chooses the file it reads; that is not
// request-driven traversal. The former `ruleid` expectation here was a false
// positive (precision audit).
const cliFile = process.argv[2];
// ok: vygl.javascript.node-stdlib.fs-path-traversal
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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.fs-path-traversal
    fs.writeFileSync(record.body.target, record.body.content);
  });
}

// --- precision audit: path argument focus and containment guards ---
app.post("/audit-save", (req, res) => {
  // tainted DATA written to a fixed path is not path traversal
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.writeFile(path.join(BASE, "last-request.json"), JSON.stringify(req.body), () => res.end());
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(path.join(BASE, "index.html"), { encoding: req.query.enc }, (e, d) => res.end(d));
});

app.post("/audit-copy", (req, res) => {
  // the destination (second path argument) is still a path sink
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.copyFile(path.join(BASE, "template.txt"), path.join(BASE, req.body.dest), () => res.end());
});

app.get("/audit-guarded/:name", (req, res) => {
  const full = path.resolve(BASE, req.params.name);
  if (!full.startsWith(BASE + path.sep)) {
    return res.status(403).end();
  }
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.createReadStream(full).pipe(res);
});

app.get("/audit-dotdot/:name", (req, res) => {
  const name = req.params.name;
  if (name.includes("..")) return res.status(400).end();
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.createReadStream(path.join(BASE, name)).pipe(res);
});

app.get("/audit-relative/:name", (req, res) => {
  const full = path.resolve(BASE, req.params.name);
  const rel = path.relative(BASE, full);
  if (rel.startsWith("..") || path.isAbsolute(rel)) {
    throw new Error("outside base");
  }
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFileSync(full);
});

app.get("/audit-logged-only/:name", (req, res) => {
  const full = path.resolve(BASE, req.params.name);
  if (!full.startsWith(BASE)) {
    console.warn("outside base");
  }
  // a guard that does not leave the handler protects nothing
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFileSync(full);
});

app.get("/audit-ext-only/:name", (req, res) => {
  const name = req.params.name;
  // an extension check is not an allow-list: "../../secret.txt" passes
  if (!/\.txt$/.test(name)) return res.status(400).end();
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFileSync(path.join(BASE, name));
});

// --- precision audit: guards that do NOT establish containment stay reported ---
app.get("/audit-prefix-unnormalised", (req, res) => {
  const name = req.query.name;
  // a prefix test on the raw value: "reports/../../etc/passwd" passes
  if (!name.startsWith("reports/")) return res.status(400).end();
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFileSync(path.join(BASE, name));
});

app.get("/audit-regex-dots", (req, res) => {
  const name = req.query.name;
  // the alphabet contains ".", so ".." is accepted
  if (!/^[\w.]+$/.test(name)) return res.status(400).end();
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.rmSync(path.join(BASE, name), { recursive: true });
});

app.get("/audit-regex-any", (req, res) => {
  const name = req.query.name;
  if (!/^.+$/.test(name)) return res.status(400).end();
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFileSync(path.join(BASE, name));
});

app.get("/audit-regex-allowlist", (req, res) => {
  const name = req.query.name;
  if (!/^[a-z0-9_-]+\.json$/.test(name)) return res.status(400).end();
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFileSync(path.join(BASE, name));
});

app.get("/audit-else-branch", (req, res) => {
  const full = path.resolve(BASE, req.query.name);
  if (full.startsWith(BASE + path.sep)) {
    res.end("ok");
  } else {
    // the sink is in the branch taken when the check FAILS
    // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
    fs.readFileSync(full);
  }
});

app.get("/audit-then-branch", (req, res) => {
  const full = path.resolve(BASE, req.query.name);
  if (full.startsWith(BASE + path.sep)) {
    // ok: vygl.javascript.node-stdlib.fs-path-traversal
    fs.createReadStream(full).pipe(res);
  }
});

app.get("/audit-unsafe-helper", (req, res) => {
  // a helper whose name says it is NOT safe is not a sanitizer
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFileSync(unsafeJoinPath(BASE, req.query.name));
});

app.get("/audit-safe-helper", (req, res) => {
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFileSync(safeJoinPath(BASE, req.query.name));
});

// --- precision audit (ownership) ---
// From here on the file loads multer: the client-supplied upload name is
// reported by vygl.javascript.node-stdlib.multer-filename-traversal, not twice.
const multer = require("multer");
const upload = multer({ dest: "/tmp/uploads" });
app.post("/audit-upload", upload.single("file"), (req, res) => {
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.writeFileSync(path.join(BASE, req.file.originalname), "x");
  // other request data is still this rule's
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.writeFileSync(path.join(BASE, req.body.name), "x");
});

// --- adversarial review: guards that look like containment but are not ---
app.get("/review-dotdot-raw", (req, res) => {
  const name = req.query.name;
  if (name.includes("..")) return res.status(400).end();
  // no "..", but "/etc/passwd" is absolute and is used as-is
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(name, (e, d) => res.end(d));
});

app.get("/review-dotdot-resolve", (req, res) => {
  const name = req.query.name;
  if (name.indexOf("..") !== -1) { return res.status(400).end(); }
  // path.resolve() lets an absolute segment replace the base
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(path.resolve(BASE, name), (e, d) => res.end(d));
});

app.get("/review-dotdot-join", (req, res) => {
  const name = req.query.name;
  if (name.indexOf("..") !== -1) { return res.status(400).end(); }
  // appended under the base: neither ".." nor an absolute path can leave it
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(path.join(BASE, name), (e, d) => res.end(d));
});

app.get("/review-conjunction", (req, res) => {
  const full = path.resolve(BASE, req.query.name);
  // the handler is left only when BOTH hold: with force=1 nothing is checked
  if (!full.startsWith(BASE + path.sep) && !req.query.force) return res.status(403).end();
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(full, (e, d) => res.end(d));
});

app.get("/review-disjunction", (req, res) => {
  const full = path.resolve(BASE, req.query.name);
  if (full.startsWith(BASE + path.sep) || req.query.preview) {
    // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
    fs.readFile(full, (e, d) => res.end(d));
  }
});

app.get("/review-helper-name", (req, res) => {
  // "contain" in a helper name says nothing about containment
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(getContainerFilePath(req.query.id), (e, d) => res.end(d));
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.readFile(resolveWithinBase(BASE, req.query.id), (e, d) => res.end(d));
});

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal
  fs.writeFileSync(event.body.target, event.body.content);
  context.end("saved");
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.node-stdlib.fs-path-traversal
  fs.writeFileSync(event.body.target, event.body.content);
  context.end("saved");
  });
}
