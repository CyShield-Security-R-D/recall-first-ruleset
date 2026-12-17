const express = require("express");
const multer = require("multer");
const fs = require("fs");
const path = require("path");

const app = express();
const upload = multer({ dest: "/tmp/uploads" });
const UPLOAD_DIR = "/var/uploads";

// --- req.file.originalname -> writeFile ---
app.post("/upload", upload.single("file"), (req, res) => {
  const dest = path.join(UPLOAD_DIR, req.file.originalname);
  const content = fs.readFileSync("/tmp/somefile");
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFile(dest, content, () => res.end("saved"));
});

// --- req.file.originalname -> createWriteStream ---
app.post("/stream-upload", upload.single("attachment"), (req, res) => {
  const dest = path.join(UPLOAD_DIR, req.file.originalname);
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  const ws = fs.createWriteStream(dest);
  ws.end("data");
  res.end("done");
});

// --- req.file.filename -> rename ---
app.post("/move", upload.single("doc"), (req, res) => {
  const dest = path.join(UPLOAD_DIR, req.file.filename);
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.rename("/tmp/tempfile", dest, () => res.end("moved"));
});

// --- req.file.originalname -> readFile (attacker reads arbitrary file) ---
app.get("/serve-upload", upload.single("file"), (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  const data = fs.readFileSync(path.join(UPLOAD_DIR, req.file.originalname));
  res.end(data);
});

// --- req.files array ---
app.post("/multi-upload", upload.array("files"), (req, res) => {
  req.files.forEach((file) => {
    const dest = path.join(UPLOAD_DIR, file.originalname);
    // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
    fs.writeFileSync(dest, Buffer.alloc(0));
  });
  res.end("saved");
});

// --- req.files array -> mkdir ---
app.post("/prepare-dirs", upload.array("files"), (req, res) => {
  req.files.forEach((file) => {
    // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
    fs.mkdirSync(path.join(UPLOAD_DIR, file.originalname), { recursive: true });
  });
  res.end("ok");
});

// --- fs.promises.writeFile ---
app.post("/async-upload", upload.single("file"), async (req, res) => {
  const dest = path.join(UPLOAD_DIR, req.file.originalname);
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  await fs.promises.writeFile(dest, Buffer.alloc(0));
  res.end("saved");
});

// --- res.sendFile with uploaded originalname ---
app.get("/serve", upload.single("file"), (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  res.sendFile(path.join(UPLOAD_DIR, req.file.originalname));
});

// --- safe: path.basename strips directory traversal ---
app.post("/safe-upload", upload.single("file"), (req, res) => {
  const safeName = path.basename(req.file.originalname);
  // ok: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(path.join(UPLOAD_DIR, safeName), Buffer.alloc(0));
  res.end("saved");
});

// --- safe: constant filename ---
app.post("/safe-fixed", upload.single("file"), (req, res) => {
  // ok: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(path.join(UPLOAD_DIR, "upload.bin"), Buffer.alloc(0));
  res.end("saved");
});

// --- source-shaped access on a NON-request file object, outside any handler ---
const staged = getStagedUpload();
// ok: vygl.javascript.node-stdlib.multer-filename-traversal
fs.writeFileSync(path.join(UPLOAD_DIR, staged.originalname), Buffer.alloc(0));

module.exports = app;

// --- precision audit ---
// A two-parameter collection callback is not an Express handler: `item.file`
// is a field of a domain object, not a multer upload.
function vyglNotARequestHandler(items) {
  items.forEach((item, index) => {
    // ok: vygl.javascript.node-stdlib.multer-filename-traversal
    fs.writeFileSync(path.join(UPLOAD_DIR, item.file.originalname), Buffer.alloc(0));
  });
}

app.post("/audit-log", upload.single("file"), (req, res) => {
  // the client file name is only written as CONTENT to a fixed path
  // ok: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.appendFileSync(path.join(UPLOAD_DIR, "uploads.log"), req.file.originalname + "\n");
  res.end("logged");
});

app.post("/audit-guarded", upload.single("file"), (req, res) => {
  const dest = path.resolve(UPLOAD_DIR, req.file.originalname);
  if (!dest.startsWith(UPLOAD_DIR + path.sep)) {
    return res.status(400).end("bad name");
  }
  // ok: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(dest, Buffer.alloc(0));
  res.end("saved");
});

app.post("/audit-unguarded", upload.single("file"), (req, res) => {
  const dest = path.resolve(UPLOAD_DIR, req.file.originalname);
  if (!dest.startsWith(UPLOAD_DIR + path.sep)) {
    console.warn("outside upload dir");
  }
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(dest, Buffer.alloc(0));
  res.end("saved");
});

app.post("/audit-prefix-unnormalised", upload.single("file"), (req, res) => {
  const name = req.file.originalname;
  // a prefix test on the raw client name: "img_/../../../etc/cron.d/x" passes
  if (!name.startsWith("img_")) return res.status(400).end("bad name");
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(path.join(UPLOAD_DIR, name), Buffer.alloc(0));
  res.end("saved");
});

app.post("/audit-allowlist", upload.single("file"), (req, res) => {
  const name = req.file.originalname;
  if (!/^[A-Za-z0-9_-]+\.png$/.test(name)) return res.status(400).end("bad name");
  // ok: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(path.join(UPLOAD_DIR, name), Buffer.alloc(0));
  res.end("saved");
});

// --- adversarial review: a dot-dot test does not stop an absolute client name ---
app.post("/review-dotdot-resolve", upload.single("file"), (req, res) => {
  const name = req.file.originalname;
  if (name.includes("..")) return res.status(400).end("bad name");
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(path.resolve(UPLOAD_DIR, name), Buffer.alloc(0));
  res.end("saved");
});

app.post("/review-dotdot-join", upload.single("file"), (req, res) => {
  const name = req.file.originalname;
  if (name.includes("..")) return res.status(400).end("bad name");
  // ok: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(path.join(UPLOAD_DIR, name), Buffer.alloc(0));
  res.end("saved");
});

app.post("/review-conjunction", upload.single("file"), (req, res) => {
  const dest = path.resolve(UPLOAD_DIR, req.file.originalname);
  if (!dest.startsWith(UPLOAD_DIR + path.sep) && !req.body.overwrite) return res.status(400).end();
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(dest, Buffer.alloc(0));
  res.end("saved");
});

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const dest = path.resolve(UPLOAD_DIR, event.file.originalname);
  if (!dest.startsWith(UPLOAD_DIR + path.sep) && !event.body.overwrite) return context.status(400).end();
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(dest, Buffer.alloc(0));
  context.end("saved");
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  const dest = path.resolve(UPLOAD_DIR, event.file.originalname);
  if (!dest.startsWith(UPLOAD_DIR + path.sep) && !event.body.overwrite) return context.status(400).end();
  // ok: vygl.javascript.node-stdlib.multer-filename-traversal
  fs.writeFileSync(dest, Buffer.alloc(0));
  context.end("saved");
  });
}
