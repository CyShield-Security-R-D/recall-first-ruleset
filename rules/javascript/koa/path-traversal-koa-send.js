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
