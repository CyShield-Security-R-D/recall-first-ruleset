const passport = require("passport");
const LocalStrategy = require("passport-local").Strategy;

// ---- sink: done(null, req.body) — whole body stored as passport user ----
passport.use(new LocalStrategy({ passReqToCallback: true }, (req, username, password, done) => {
  // ruleid: vygl.javascript.trustbound.passport-session-taint
  return done(null, req.body);
}));

// ---- sink: done(null, tainted) with individual field ----
passport.use("admin-local", new LocalStrategy({ passReqToCallback: true }, (req, username, password, done) => {
  // ruleid: vygl.javascript.trustbound.passport-session-taint
  return done(null, { id: req.body.userId, role: req.body.role });
}));

// ---- sink: req.login() with unvalidated user object from body ----
const express = require("express");
const app = express();
app.post("/login", (req, res) => {
  // ruleid: vygl.javascript.trustbound.passport-session-taint
  req.login(req.body, (err) => {
    if (err) return res.status(500).send(err);
    res.send("ok");
  });
});

// ---- sink: manual req.user assignment from headers ----
app.use((req, res, next) => {
  // ruleid: vygl.javascript.trustbound.passport-session-taint
  req.user = req.headers["x-user-context"];
  next();
});

// ---- sink: req.user from query param ----
app.get("/switch-user", (req, res, next) => {
  // ruleid: vygl.javascript.trustbound.passport-session-taint
  req.user = req.query.impersonate;
  res.send("ok");
});

// ---- ok: `.body` read on a non-request object (not the handler req param) — anchored source binds $REQ to req ----
app.post("/import", (req, res) => {
  const snapshot = loadSnapshot();
  // ok: vygl.javascript.trustbound.passport-session-taint
  req.user = snapshot.body.user;
  res.send("ok");
});

// ---- ok: done() called with DB-loaded user record, not request data ----
passport.use("safe-local", new LocalStrategy(async (username, password, done) => {
  const user = await db.findByUsername(username);
  if (!user || !user.verifyPassword(password)) {
    return done(null, false);
  }
  // ok: vygl.javascript.trustbound.passport-session-taint
  return done(null, user);
}));

// ---- ok: req.login with DB-loaded user ----
app.post("/login-safe", async (req, res) => {
  const user = await db.findVerifiedUser(TRUSTED_ID);
  // ok: vygl.javascript.trustbound.passport-session-taint
  req.login(user, (err) => {
    if (err) return res.status(500).send(err);
    res.send("ok");
  });
});
