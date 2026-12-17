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

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.sendfile-path-traversal
    fs.readFileSync(comment.body);
    return index;
  });
}

fastify.post("/note", async (req, reply) => {
  // tainted DATA written to a fixed path is not path traversal
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  fs.writeFileSync(path.join(ROOT, "note.txt"), req.body.text);
  return { ok: true };
});
fastify.get("/guarded", async (req, reply) => {
  const full = path.resolve(ROOT, req.query.file);
  if (!full.startsWith(ROOT + path.sep)) {
    return reply.code(403).send();
  }
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(full));
});

// a project helper named for the containment it performs is trusted; one
// whose name says it is NOT safe (unsafe*, insecure*) is not
fastify.get("/helper", async (req, reply) => {
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(safeJoin(ROOT, req.query.file)));
});
fastify.get("/helper-unsafe", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(buildUnsafePath(ROOT, req.query.file)));
});

// --- review pass: guards that do not contain ---
fastify.get("/raw-prefix", async (req, reply) => {
  const name = req.query.file;
  // a prefix check on the raw request value is not containment
  if (!name.startsWith("report_")) return reply.code(400).send();
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(path.join(ROOT, name)));
});
fastify.get("/match-anything", async (req, reply) => {
  const name = req.query.file;
  // anchored, but `.+` validates nothing
  if (!/^.+$/.test(name)) return reply.code(400).send();
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(path.join(ROOT, name)));
});

// --- review pass 2: a dot-dot check does not stop an absolute path; it is a guard only
// where the value is then appended under a base with path.join ---
fastify.get("/dotdot-then-resolve", async (req, reply) => {
  const name = req.query.file;
  if (name.includes("..")) return reply.code(400).send();
  // path.resolve lets an absolute segment replace the base
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(path.resolve(ROOT, name)));
});
fastify.get("/dotdot-then-join", async (req, reply) => {
  const name = req.query.file;
  if (name.includes("..")) return reply.code(400).send();
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(path.join(ROOT, name)));
});

// --- review pass 2: a hook registered inline is a request handler too, whatever its
// parameters are called; a two-parameter callback of an unrelated method is not ---
fastify.addHook('preHandler', async (q, r) => {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return r.sendFile(q.query.file);
});
items.forEach(async (q, r) => {
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  return r.sendFile(q.query.file);
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.sendfile-path-traversal
    return r.sendFile(q.query.file);
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.sendfile-path-traversal
    return done.sendFile(job.query.file);
  },
};

// --- review pass 3: a prefix check against a bare separator holds for every absolute
// path, so it contains nothing (safe twin: the `guarded` case above, checked against the base directory) ---
fastify.get("/trivial-prefix", async (req, reply) => {
  const full = path.normalize(req.query.file);
  if (!full.startsWith("/")) return reply.code(400).send();
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return reply.send(fs.createReadStream(full));
});

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal
  return { statusCode: 200, body: fs.readFileSync(payload.file, "utf8") };
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.fastify.sendfile-path-traversal
  return { statusCode: 200, body: fs.readFileSync(payload.file, "utf8") };
});
