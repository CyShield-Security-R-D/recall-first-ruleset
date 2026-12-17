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

// --- precision audit ---
// A two-parameter callback is not an Express handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.express.open-redirect
    response.redirect(comment.body);
    return index;
  });
}

app.get("/item/:id", (req, res) => {
  // fixed local path prefix: the target cannot leave this site
  // ok: vygl.javascript.express.open-redirect
  res.redirect("/items/" + req.params.id);
});

app.get("/item2/:id", (req, res) => {
  // ok: vygl.javascript.express.open-redirect
  res.redirect(302, `/items/${req.params.id}/edit`);
});

app.get("/sso", (req, res) => {
  // fixed origin
  // ok: vygl.javascript.express.open-redirect
  res.redirect("https://sso.example.com/login?state=" + req.query.state);
});

app.get("/slash", (req, res) => {
  // "/" + "/evil.example" is a protocol-relative URL: still an open redirect
  // ruleid: vygl.javascript.express.open-redirect
  res.redirect("/" + req.query.next);
});

app.get("/coded", (req, res) => {
  // ruleid: vygl.javascript.express.open-redirect
  res.redirect(301, req.query.next);
});

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
app.get("/mw-next", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.express.open-redirect
  s.redirect(q.query.next);
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.express.open-redirect
  s.redirect(q.query.next);
});

// --- review pass 2: deprecated argument order res.redirect(url, status) ---
app.get("/review-legacy-order", (req, res) => {
  // ruleid: vygl.javascript.express.open-redirect
  res.redirect(req.query.next, 301);
});
app.get("/review-status-first-fixed", (req, res) => {
  // ok: vygl.javascript.express.open-redirect
  res.redirect(302, "/account/" + req.query.tab);
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.express.open-redirect
  s.redirect(q.query.next);
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.express.open-redirect
  done.redirect(job.query.next);
}));
