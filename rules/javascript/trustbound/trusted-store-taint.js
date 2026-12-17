const express = require("express");
const { z } = require("zod");

const app = express();
app.use(express.json());

// ---- sink: app.locals from request body ----
app.post("/config", (req, res) => {
  // ruleid: vygl.javascript.trustbound.trusted-store-taint
  app.locals.adminUser = req.body.adminUser;
  res.send("ok");
});

// ---- sink: res.locals from query param ----
app.use((req, res, next) => {
  // ruleid: vygl.javascript.trustbound.trusted-store-taint
  res.locals.currentUser = req.query.user;
  next();
});

// ---- sink: app.locals computed key from headers ----
app.use((req, res, next) => {
  // ruleid: vygl.javascript.trustbound.trusted-store-taint
  app.locals[req.headers["x-tenant"]] = req.body.config;
  next();
});

// ---- sink: signed cookie with tainted body value ----
app.post("/set-role", (req, res) => {
  // ruleid: vygl.javascript.trustbound.trusted-store-taint
  res.cookie("role", req.body.role, { signed: true, httpOnly: true });
  res.send("ok");
});

// ---- sink: httpOnly cookie with tainted userId ----
app.post("/set-user", (req, res) => {
  // ruleid: vygl.javascript.trustbound.trusted-store-taint
  res.cookie("userId", req.body.userId, { httpOnly: true, secure: true });
  res.send("ok");
});

// ---- ok: `.body` read on a non-request object (not the handler req param) — anchored source binds $REQ to req ----
app.post("/import", (req, res) => {
  const snapshot = loadSnapshot();
  // ok: vygl.javascript.trustbound.trusted-store-taint
  res.locals.imported = snapshot.body.value;
  res.send("ok");
});

// ---- ok: app.locals set from DB-sourced constant value ----
app.locals.version = "1.0.0";
// ok: vygl.javascript.trustbound.trusted-store-taint
app.locals.config = { maxUploadSize: 10 * 1024 * 1024 };

// ---- ok: signed cookie set from authenticated principal ----
async function loginSafe(req, res) {
  const user = await db.findVerifiedUser(AUTHENTICATED_ID);
  // ok: vygl.javascript.trustbound.trusted-store-taint
  res.cookie("userId", user.id, { signed: true, httpOnly: true, secure: true });
  res.send("ok");
}
