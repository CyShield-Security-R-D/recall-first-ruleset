const fastify = require("fastify")();
const fs = require("fs");
const path = require("path");
const ROOT = "/var/www/files";

fastify.register(require("@fastify/static"), { root: ROOT });

// --- reply.sendFile / reply.download ---
fastify.get("/download", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return reply.sendFile(req.query.file);
});

fastify.get("/get/:name", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return reply.download(req.params.name);
});

// --- fs read sinks ---
fastify.get("/read", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  const data = fs.readFileSync(path.join(ROOT, req.query.path));
  return data.toString();
});

fastify.get("/stream", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(path.join(ROOT, req.query.file)));
});

fastify.get("/pread", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  const data = await fs.promises.readFile(path.join(ROOT, req.query.file));
  return reply.send(data);
});

// --- fs write/delete sinks ---
fastify.post("/write", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  fs.writeFileSync(path.join(ROOT, req.body.filename), req.body.content);
  return { ok: true };
});

fastify.delete("/remove", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  await fs.promises.unlink(path.join(ROOT, req.query.file));
  return { ok: true };
});

fastify.post("/mkdir", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  fs.mkdirSync(path.join(ROOT, req.body.dir), { recursive: true });
  return { ok: true };
});

fastify.get("/stat", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  const st = fs.statSync(path.join(ROOT, req.query.file));
  return st;
});

// --- from headers ---
fastify.get("/from-header", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  const data = fs.readFileSync(path.join(ROOT, req.headers["x-filename"]));
  return data.toString();
});

// --- safe variants ---
fastify.get("/safe-download", async (req, reply) => {
  const safe = path.basename(req.query.file);
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  return reply.sendFile(safe);
});

fastify.get("/safe-static", async (req, reply) => {
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  return reply.sendFile("logo.png");
});

fastify.get("/safe-read", async (req, reply) => {
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  const data = fs.readFileSync(path.join(ROOT, "manifest.json"));
  return reply.send(data);
});

const sanitize = require("sanitize-filename");

fastify.get("/safe-sanitize", async (req, reply) => {
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  return reply.sendFile(sanitize(req.query.file));
});

fastify.get("/safe-num", async (req, reply) => {
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  const data = fs.readFileSync(path.join(ROOT, Number(req.query.id) + ".bin"));
  return data.toString();
});

fastify.get("/safe-int", async (req, reply) => {
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  const data = fs.readFileSync(path.join(ROOT, parseInt(req.params.id, 10) + ".bin"));
  return data.toString();
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.sendfile-path-traversal
fs.readFileSync(path.join(ROOT, cfg.query.path));

module.exports = fastify;
