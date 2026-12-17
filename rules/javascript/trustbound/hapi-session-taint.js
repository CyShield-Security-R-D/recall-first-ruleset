// --- precision audit (ownership) ---
// This block sits BEFORE hapi is loaded, i.e. it behaves like an Express file:
// the property write belongs to express-session-taint, while the yar API is
// hapi-specific and stays here.
function vyglOwnershipProbe(request, h) {
  // ok: vygl.javascript.trustbound.hapi-session-taint
  request.session.userId = request.query.userId;
  // ruleid: vygl.javascript.trustbound.hapi-session-taint
  request.yar.set("userId", request.query.userId);
}
// --- end precision audit (ownership) ---

const Hapi = require("@hapi/hapi");
const { z } = require("zod");

const server = Hapi.server({ port: 3000 });

// ---- sink: yar.set with payload field ----
server.route({
  method: "POST",
  path: "/login",
  handler: (request, h) => {
    // ruleid: vygl.javascript.trustbound.hapi-session-taint
    request.yar.set("userId", request.payload.userId);
    return "ok";
  },
});

// ---- sink: yar.set with full payload ----
server.route({
  method: "POST",
  path: "/session-store",
  handler: (request, h) => {
    // ruleid: vygl.javascript.trustbound.hapi-session-taint
    request.yar.set("user", request.payload);
    return "ok";
  },
});

// ---- sink: cookieAuth.set with tainted role from query ----
server.route({
  method: "GET",
  path: "/set-role",
  handler: (request, h) => {
    // ruleid: vygl.javascript.trustbound.hapi-session-taint
    request.cookieAuth.set({ role: request.query.role });
    return "ok";
  },
});

// ---- sink: credentials override from headers ----
server.route({
  method: "GET",
  path: "/impersonate",
  handler: (request, h) => {
    // ruleid: vygl.javascript.trustbound.hapi-session-taint
    request.auth.credentials = request.headers["x-impersonate"];
    return "ok";
  },
});

// ---- sink: params into session ----
server.route({
  method: "GET",
  path: "/switch/{orgId}",
  handler: (request, h) => {
    // ruleid: vygl.javascript.trustbound.hapi-session-taint
    request.yar.set("orgId", request.params.orgId);
    return "ok";
  },
});

// ---- ok: `.payload` read on a non-request object (not the handler param) — anchored source binds $REQ to request ----
server.route({
  method: "POST",
  path: "/import",
  handler: (request, h) => {
    const snapshot = loadSnapshot();
    // ok: vygl.javascript.trustbound.hapi-session-taint
    request.yar.set("imported", snapshot.payload.value);
    return "ok";
  },
});

// ---- ok: yar.set called with DB-sourced value ----
server.route({
  method: "POST",
  path: "/login-safe",
  handler: async (request, h) => {
    const user = await db.findVerifiedUser(AUTHENTICATED_ID);
    // ok: vygl.javascript.trustbound.hapi-session-taint
    request.yar.set("userId", user.id);
    return "ok";
  },
});

// ---- ok: Joi-validated before session write ----
const Joi = require("joi");
server.route({
  method: "POST",
  path: "/login-joi",
  handler: async (request, h) => {
    const schema = Joi.object({ userId: Joi.string().uuid().required() });
    const parsed = Joi.attempt(request.payload, schema);
    // ok: vygl.javascript.trustbound.hapi-session-taint
    request.yar.set("userId", parsed.userId);
    return "ok";
  },
});

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.trustbound.hapi-session-taint
    record.cookieAuth.set({ role: record.query.role });
  });
}
