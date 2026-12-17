// --- precision audit (ownership) ---
// This block sits BEFORE Fastify is loaded, i.e. it behaves like an Express
// file: the property write belongs to express-session-taint, while the
// secure-session `.set()` API is Fastify-specific and stays here.
function vyglOwnershipProbe(request, reply) {
  // ok: vygl.javascript.trustbound.fastify-session-taint
  request.session.userId = request.body.userId;
  // ruleid: vygl.javascript.trustbound.fastify-session-taint
  request.session.set("userId", request.body.userId);
}
// --- end precision audit (ownership) ---

const fastify = require("fastify")({ logger: false });
const { z } = require("zod");

// @fastify/secure-session / fastify-session

// ---- sink: request.session.set() with tainted value ----
fastify.post("/login", async (request, reply) => {
  // ruleid: vygl.javascript.trustbound.fastify-session-taint
  request.session.set("userId", request.body.userId);
  return { ok: true };
});

// ---- sink: direct property assignment from body ----
fastify.post("/login2", async (request, reply) => {
  // ruleid: vygl.javascript.trustbound.fastify-session-taint
  request.session.userId = request.body.userId;
  return { ok: true };
});

// ---- sink: role assignment from query param ----
fastify.get("/set-role", async (request, reply) => {
  // ruleid: vygl.javascript.trustbound.fastify-session-taint
  request.session.role = request.query.role;
  return { ok: true };
});

// ---- sink: org from path param ----
fastify.get("/switch/:orgId", async (request, reply) => {
  // ruleid: vygl.javascript.trustbound.fastify-session-taint
  request.session.orgId = request.params.orgId;
  return { ok: true };
});

// ---- sink: header value into session ----
fastify.post("/impersonate", async (request, reply) => {
  // ruleid: vygl.javascript.trustbound.fastify-session-taint
  request.session.impersonating = request.headers["x-impersonate"];
  return { ok: true };
});

// ---- sink: mass-assign body into session ----
fastify.post("/bulk-session", async (request, reply) => {
  // ruleid: vygl.javascript.trustbound.fastify-session-taint
  Object.assign(request.session, request.body);
  return { ok: true };
});

// ---- sink: cookie value into session ----
fastify.get("/restore", async (request, reply) => {
  // ruleid: vygl.javascript.trustbound.fastify-session-taint
  request.session.set("token", request.cookies.savedToken);
  return { ok: true };
});

// ---- ok: `.body` read on a non-request object (not the handler param) — anchored source binds $REQ to request ----
fastify.post("/import", async (request, reply) => {
  const snapshot = await loadSnapshot();
  // ok: vygl.javascript.trustbound.fastify-session-taint
  request.session.set("imported", snapshot.body.value);
  return { ok: true };
});

// ---- ok: session field sourced from verified DB record, not request ----
fastify.post("/login-safe", async (request, reply) => {
  const user = await db.findVerifiedUser(AUTHENTICATED_ID);
  // ok: vygl.javascript.trustbound.fastify-session-taint
  request.session.set("userId", user.id);
  return { ok: true };
});

// ---- ok: Zod-validated before session write ----
const loginSchema = z.object({ userId: z.string().uuid() });
fastify.post("/login-validated", async (request, reply) => {
  const parsed = loginSchema.parse(request.body);
  // ok: vygl.javascript.trustbound.fastify-session-taint
  request.session.userId = parsed.userId;
  return { ok: true };
});

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.trustbound.fastify-session-taint
    record.session.set("userId", record.body.userId);
  });
}
