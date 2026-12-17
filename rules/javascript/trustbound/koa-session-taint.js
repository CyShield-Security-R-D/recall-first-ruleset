const Koa = require("koa");
const session = require("koa-session");
const { z } = require("zod");

const app = new Koa();
app.keys = ["s3cr3t"];
app.use(session({}, app));

// ---- sink: direct field assignment from ctx.request.body ----
app.use(async (ctx) => {
  if (ctx.path === "/login" && ctx.method === "POST") {
    // ruleid: vygl.javascript.trustbound.koa-session-taint
    ctx.session.userId = ctx.request.body.userId;
    ctx.body = "ok";
  }
});

// ---- sink: role from query param ----
app.use(async (ctx) => {
  if (ctx.path === "/set-role") {
    // ruleid: vygl.javascript.trustbound.koa-session-taint
    ctx.session.role = ctx.query.role;
    ctx.body = "ok";
  }
});

// ---- sink: org from params ----
app.use(async (ctx) => {
  if (ctx.path === "/switch") {
    // ruleid: vygl.javascript.trustbound.koa-session-taint
    ctx.session.orgId = ctx.params.orgId;
    ctx.body = "ok";
  }
});

// ---- sink: header value ----
app.use(async (ctx) => {
  // ruleid: vygl.javascript.trustbound.koa-session-taint
  ctx.session.impersonating = ctx.headers["x-impersonate"];
  ctx.body = "ok";
});

// ---- sink: mass-assign request body into session ----
app.use(async (ctx) => {
  if (ctx.path === "/merge") {
    // ruleid: vygl.javascript.trustbound.koa-session-taint
    Object.assign(ctx.session, ctx.request.body);
    ctx.body = "ok";
  }
});

// ---- sink: cookie value ----
app.use(async (ctx) => {
  // ruleid: vygl.javascript.trustbound.koa-session-taint
  ctx.session.savedToken = ctx.cookies.get("legacy_token");
  ctx.body = "ok";
});

// ---- ok: `.request.body` read on a non-ctx object (not the middleware ctx param) — anchored source binds $CTX to ctx ----
app.use(async (ctx) => {
  const snapshot = loadSnapshot();
  // ok: vygl.javascript.trustbound.koa-session-taint
  ctx.session.imported = snapshot.request.body.value;
  ctx.body = "ok";
});

// ---- ok: value sourced from verified DB lookup, no request taint ----
app.use(async (ctx) => {
  const user = await db.findVerifiedUser(AUTHENTICATED_ID);
  // ok: vygl.javascript.trustbound.koa-session-taint
  ctx.session.userId = user.id;
  ctx.body = "ok";
});

// ---- ok: Zod schema validates before session write ----
const schema = z.object({ userId: z.string().uuid() });
app.use(async (ctx) => {
  const parsed = schema.parse(ctx.request.body);
  // ok: vygl.javascript.trustbound.koa-session-taint
  ctx.session.userId = parsed.userId;
  ctx.body = "ok";
});

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record) => {
    // ok: vygl.javascript.trustbound.koa-session-taint
    record.session.userId = record.request.body.userId;
  });
}

// --- precision audit (ownership) ---
// A route callback whose first parameter is an Express-style `req` is not a Koa
// context; `req.session` writes are reported by express-session-taint.
expressApp.post("/login", (req, res) => {
  // ok: vygl.javascript.trustbound.koa-session-taint
  req.session.role = req.query.role;
});
// An unconventional context name is still bound by the router registration.
router.post("/become", async (c, next) => {
  // ruleid: vygl.javascript.trustbound.koa-session-taint
  c.session.role = c.query.role;
});
