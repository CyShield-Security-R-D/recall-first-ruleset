const express = require("express");
const app = express();

const ALLOWED = { home: "/dashboard", help: "/help" };

app.get("/go", (req, res) => {
  // ruleid: vygl.javascript.express.open-redirect
  res.redirect(req.query.next);
});

app.get("/login-return", (req, res) => {
  // ruleid: vygl.javascript.express.open-redirect
  res.location(req.body.returnTo);
  res.end();
});

app.get("/safe", (req, res) => {
  const dest = ALLOWED[req.query.to] || "/dashboard";
  // ok: vygl.javascript.express.open-redirect
  res.redirect(dest);
});

app.get("/safe-static", (req, res) => {
  // ok: vygl.javascript.express.open-redirect
  res.redirect("/login");
});

// source-shaped access on a NON-request object, outside any handler:
// the old unanchored rule flagged this; the handler-anchored rule must not.
const cfg = loadConfig();
const resp = getResponse();
// ok: vygl.javascript.express.open-redirect
resp.redirect(cfg.query.next);
