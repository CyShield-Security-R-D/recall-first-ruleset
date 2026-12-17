const express = require("express");
const session = require("express-session");
const Joi = require("joi");
const { z } = require("zod");

const app = express();
app.use(express.json());
app.use(session({ secret: "s3cr3t", resave: false, saveUninitialized: false }));

// ---- sink: direct field assignment from req.body ----
app.post("/login", (req, res) => {
  // ruleid: vygl.javascript.trustbound.express-session-taint
  req.session.userId = req.body.userId;
  res.send("ok");
});

// ---- sink: direct field assignment from req.query ----
app.get("/set-role", (req, res) => {
  // ruleid: vygl.javascript.trustbound.express-session-taint
  req.session.role = req.query.role;
  res.send("ok");
});

// ---- sink: direct assignment from req.params ----
app.get("/switch/:orgId", (req, res) => {
  // ruleid: vygl.javascript.trustbound.express-session-taint
  req.session.orgId = req.params.orgId;
  res.send("ok");
});

// ---- sink: direct assignment from req.headers ----
app.post("/impersonate", (req, res) => {
  // ruleid: vygl.javascript.trustbound.express-session-taint
  req.session.impersonating = req.headers["x-impersonate-user"];
  res.send("ok");
});

// ---- sink: computed key assignment ----
app.post("/set-flag", (req, res) => {
  const key = req.body.key;
  // ruleid: vygl.javascript.trustbound.express-session-taint
  req.session[key] = req.body.value;
  res.send("ok");
});

// ---- sink: mass-assign whole body into session ----
app.post("/session-merge", (req, res) => {
  // ruleid: vygl.javascript.trustbound.express-session-taint
  Object.assign(req.session, req.body);
  res.send("ok");
});

// ---- sink: storing full body as user object ----
app.post("/login2", (req, res) => {
  // ruleid: vygl.javascript.trustbound.express-session-taint
  req.session.user = req.body;
  res.send("ok");
});

// ---- sink: cookies value into session ----
app.get("/restore", (req, res) => {
  // ruleid: vygl.javascript.trustbound.express-session-taint
  req.session.token = req.cookies.savedToken;
  res.send("ok");
});

// ---- ok: `.body` read on a non-request object (not the handler's req param) — anchored source binds $REQ to req only ----
app.post("/import", (req, res) => {
  const snapshot = loadSnapshotFromDb();
  // ok: vygl.javascript.trustbound.express-session-taint
  req.session.imported = snapshot.body.value;
  res.send("ok");
});

// ---- ok: value comes from authenticated principal object, not from request data ----
app.post("/login-safe", async (req, res) => {
  const user = await db.findUserById(AUTHENTICATED_USER_ID);
  // ok: vygl.javascript.trustbound.express-session-taint
  req.session.userId = user.id;
  res.send("ok");
});

// ---- ok: Zod schema validates before assignment ----
const loginSchema = z.object({ userId: z.string().uuid() });
app.post("/login-zod", (req, res) => {
  const parsed = loginSchema.parse(req.body);
  // ok: vygl.javascript.trustbound.express-session-taint
  req.session.userId = parsed.userId;
  res.send("ok");
});

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.trustbound.express-session-taint
    record.session.userId = record.body.userId;
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.trustbound.express-session-taint
  event.session.userId = event.body.userId;
  context.send("ok");
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.trustbound.express-session-taint
  event.session.userId = event.body.userId;
  context.send("ok");
  });
}

// --- precision audit (ownership) ---
// From here on the file loads Fastify: the same `request.session` write is
// reported by vygl.javascript.trustbound.fastify-session-taint, not twice.
const fastifyApp = require("fastify")();
fastifyApp.post("/fastify-login", async (request, reply) => {
  // ok: vygl.javascript.trustbound.express-session-taint
  request.session.userId = request.body.userId;
  reply.send("ok");
});
