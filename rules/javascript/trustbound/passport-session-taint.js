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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.trustbound.passport-session-taint
    return done(null, record.body);
  });
}

// A Node-style callback that is not the verify callback of the enclosing
// function, or `cb(null, value)` in a file that never loads passport, does not
// establish a passport user.
app.post("/avatar", (req, res) => {
  storage.resolveName(req, (err, cb) => {
    // ok: vygl.javascript.trustbound.passport-session-taint
    finish(null, req.body.filename);
  });
});

passport.use(new LocalStrategy({ passReqToCallback: true }, (req, username, password, done) => {
  findUser(username, password, (err, user) => {
    // ok: vygl.javascript.trustbound.passport-session-taint
    done(null, user, { message: req.body.note });
  });
}));

// --- precision audit (ownership) ---
// A write to `req.session.user` is a session write (express-session-taint), not
// an overwrite of the Passport principal.
function vyglSessionWrite(req, res) {
  // ok: vygl.javascript.trustbound.passport-session-taint
  req.session.user = req.body;
  // ruleid: vygl.javascript.trustbound.passport-session-taint
  req.user = req.body;
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.trustbound.passport-session-taint
  event.login(event.body, (err) => {
    if (err) return context.status(500).send(err);
    context.send("ok");
  });
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.trustbound.passport-session-taint
  event.login(event.body, (err) => {
    if (err) return context.status(500).send(err);
    context.send("ok");
  });
  });
}
