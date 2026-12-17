const Koa = require("koa");
const Router = require("@koa/router");
const send = require("koa-send");
const fs = require("fs");
const path = require("path");
const sanitize = require("sanitize-filename");

const app = new Koa();
const router = new Router();
const ROOT = "/public";

// --- koa-send with ctx.params ---
router.get("/file/:file", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, ctx.params.file);
});

// --- koa-send with ctx.query ---
router.get("/dl", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, ctx.query.name);
});

// --- koa-send with ctx.request.body ---
router.post("/upload", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, ctx.request.body.filename);
});

// --- fs.readFile with ctx.query ---
router.get("/read", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  fs.readFile(path.join("/data", ctx.query.name), (err, data) => {
    ctx.body = data;
  });
});

// --- fs.createReadStream with ctx.params ---
router.get("/stream/:doc", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(path.join(ROOT, ctx.params.doc));
});

// --- fs.promises.readFile with ctx.query ---
router.get("/async-read", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  const data = await fs.promises.readFile(path.join(ROOT, ctx.query.file));
  ctx.body = data;
});

// --- fs.writeFileSync with ctx.request.body ---
router.post("/write", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  fs.writeFileSync(path.join(ROOT, ctx.request.body.target), ctx.request.body.content);
});

// --- fs.promises.unlink with ctx.query ---
router.delete("/remove", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  await fs.promises.unlink(path.join(ROOT, ctx.query.file));
});

// --- fs.mkdirSync with ctx.request.body ---
router.post("/mkdir", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  fs.mkdirSync(path.join(ROOT, ctx.request.body.dir), { recursive: true });
});

// --- fs.statSync with ctx.query ---
router.get("/stat", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  const stat = fs.statSync(path.join(ROOT, ctx.query.file));
  ctx.body = stat;
});

// --- from headers (bracket notation) ---
router.get("/from-header", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.readFileSync(path.join(ROOT, ctx.headers["x-file"]));
});

// --- ok: ctx-shaped access on a NON-ctx object at top level (old unanchored rule would flag) ---
const cfg = loadConfig();
// ok: vygl.javascript.koa.path-traversal-koa-send
fs.readFileSync(path.join(ROOT, cfg.query.file));

// --- safe: path.basename strips traversal ---
router.get("/safe/:file", async (ctx) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, path.basename(ctx.params.file), { root: ROOT });
});

// --- safe: sanitize-filename strips traversal ---
router.get("/safe-sanitize/:file", async (ctx) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, sanitize(ctx.params.file), { root: ROOT });
});

// --- safe: Number() coerces to a numeric id ---
router.get("/safe-num", async (ctx) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  fs.readFileSync(path.join(ROOT, String(Number(ctx.query.id))));
});

// --- safe: parseInt() coerces to a numeric id ---
router.get("/safe-parseint", async (ctx) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  fs.readFileSync(path.join(ROOT, String(parseInt(ctx.query.id, 10))));
});

// --- safe: constant path ---
router.get("/safe-static", async (ctx) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, "index.html", { root: ROOT });
});

// --- safe: constant fs read ---
router.get("/safe-read", async (ctx) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.readFileSync(path.join(ROOT, "static.txt"));
});

app.use(router.routes());
module.exports = app;

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.path-traversal-koa-send
    fs.readFileSync(s.query.text);
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.path-traversal-koa-send
    fs.readFileSync(item.params.id);
    return next;
  });
}

router.post("/note", async (ctx) => {
  // tainted DATA written to a fixed path is not path traversal
  // ok: vygl.javascript.koa.path-traversal-koa-send
  fs.writeFileSync(path.join(ROOT, "note.txt"), ctx.request.body.text);
});
router.get("/guarded", async (ctx) => {
  const full = path.resolve(ROOT, ctx.query.name);
  if (!full.startsWith(ROOT + path.sep)) {
    ctx.throw(403);
    return;
  }
  // ok: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(full);
});
router.get("/send-opts", async (ctx) => {
  // only the path argument of koa-send is a traversal sink
  // ok: vygl.javascript.koa.path-traversal-koa-send
  await send(ctx, "index.html", { maxage: Number(ctx.query.maxage) || 0, immutable: ctx.query.immutable });
});

// a project helper named for the containment it performs is trusted; one
// whose name says it is NOT safe (unsafe*, insecure*) is not
router.get("/helper", async (ctx) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(securePath(ROOT, ctx.query.file));
});
router.get("/helper-unsafe", async (ctx) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(insecurePathJoin(ROOT, ctx.query.file));
});

// --- review pass: guards that do not contain, and handlers behind middleware ---
router.get("/raw-prefix", async (ctx) => {
  const name = ctx.query.name;
  // a prefix check on the raw request value is not containment
  if (!name.startsWith("report_")) return ctx.throw(400);
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(path.join(ROOT, name));
});
router.get("/match-anything", async (ctx) => {
  const name = ctx.query.name;
  // anchored, but `.+` validates nothing
  if (!/^.+$/.test(name)) return ctx.throw(400);
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(path.join(ROOT, name));
});
// inline registration behind middleware, context parameter not called ctx
router.get("/behind-middleware", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  c.body = fs.createReadStream(path.join(ROOT, c.query.name));
});

// --- review pass 2: a dot-dot check does not stop an absolute path; it is a guard only
// where the value is then appended under a base with path.join ---
router.get("/dotdot-then-resolve", async (ctx) => {
  const name = ctx.query.name;
  if (name.includes("..")) return ctx.throw(400);
  // path.resolve lets an absolute segment replace the base
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(path.resolve(ROOT, name));
});
router.get("/dotdot-then-join", async (ctx) => {
  const name = ctx.query.name;
  if (name.includes("..")) return ctx.throw(400);
  // ok: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(path.join(ROOT, name));
});

// --- review pass 3: a prefix check against a bare separator holds for every absolute
// path, so it contains nothing (safe twin: the `guarded` case above, checked against the base directory) ---
router.get("/trivial-prefix", async (ctx) => {
  const full = path.normalize(ctx.query.name);
  if (!full.startsWith("/")) return ctx.throw(400);
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  ctx.body = fs.createReadStream(full);
});

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send
  return { statusCode: 200, body: fs.readFileSync(event.headers['x-file-name'], "utf8") };
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.koa.path-traversal-koa-send
  return { statusCode: 200, body: fs.readFileSync(event.headers['x-file-name'], "utf8") };
});
