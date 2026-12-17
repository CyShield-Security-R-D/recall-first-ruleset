const express = require("express");
const path = require("path");
const app = express();

app.set("views", "./views");
app.set("view engine", "ejs");

// --- req.query.template directly as view name ---
app.get("/view", (req, res) => {
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(req.query.template);
});

// --- req.params.page as view name ---
app.get("/page/:name", (req, res) => {
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(req.params.name, { user: "alice" });
});

// --- req.body.view as view name ---
app.post("/render", (req, res) => {
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(req.body.view, req.body.data);
});

// --- req.query.lang used to build locale-specific template ---
app.get("/locale", (req, res) => {
  const template = `${req.query.lang}/home`;
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(template);
});

// --- cookie-based template selection ---
app.get("/themed", (req, res) => {
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(req.cookies.theme);
});

// --- safe: constant view name ---
app.get("/safe-static", (req, res) => {
  // ok: vygl.javascript.express.render-view-traversal
  res.render("dashboard");
});

// --- safe: path.basename ---
app.get("/safe-basename", (req, res) => {
  const view = path.basename(req.query.template);
  // ok: vygl.javascript.express.render-view-traversal
  res.render(view);
});

// --- safe: sanitize ---
app.get("/safe-sanitize", (req, res) => {
  // ok: vygl.javascript.express.render-view-traversal
  res.render(sanitize(req.query.template));
});

// --- safe: numeric coercion ---
app.get("/safe-num", (req, res) => {
  // ok: vygl.javascript.express.render-view-traversal
  res.render("page" + Number(req.query.id));
});

app.get("/safe-parseint", (req, res) => {
  // ok: vygl.javascript.express.render-view-traversal
  res.render("page" + parseInt(req.query.id));
});

// source-shaped access on a NON-request object, outside any handler:
// the old unanchored rule flagged this; the handler-anchored rule must not.
const cfg = loadConfig();
const resp = getResponse();
// ok: vygl.javascript.express.render-view-traversal
resp.render(cfg.query.template);

module.exports = app;
