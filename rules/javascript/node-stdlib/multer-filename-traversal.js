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
