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

// --- precision audit ---
// (item, out) is not (req, res)
function draw(item, out) {
  // ok: vygl.javascript.express.render-view-traversal
  out.render(item.params.view);
}

app.get("/profile", (req, res) => {
  // tainted template LOCALS do not select the view file
  // ok: vygl.javascript.express.render-view-traversal
  res.render("profile", { name: req.query.name });
});

app.get("/checked/:name", (req, res) => {
  const name = req.params.name;
  if (!/^[a-z0-9_-]+$/.test(name)) {
    return res.status(404).end();
  }
  // ok: vygl.javascript.express.render-view-traversal
  res.render(name);
});

// a project helper named for the containment it performs is trusted; one
// whose name says it is NOT safe (unsafe*, insecure*) is not
app.get("/helper", (req, res) => {
  // ok: vygl.javascript.express.render-view-traversal
  res.render(sanitizeViewName(req.query.view));
});
app.get("/helper-unsafe", (req, res) => {
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(unsafeViewName(req.query.view));
});

// --- review pass: containment guards ---
app.get("/view-guarded", (req, res) => {
  const viewFile = path.resolve(VIEW_DIR, req.query.view);
  if (!viewFile.startsWith(VIEW_DIR + path.sep)) {
    return res.status(403).end();
  }
  // ok: vygl.javascript.express.render-view-traversal
  res.render(viewFile);
});
app.get("/view-raw-prefix", (req, res) => {
  const view = req.query.view;
  // a prefix check on the raw request value is not containment
  if (!view.startsWith("pages/")) return res.status(400).end();
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(view);
});
// inline registration behind middleware, request parameter not called req
app.get("/view-behind-middleware", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.express.render-view-traversal
  s.render(q.query.view);
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.express.render-view-traversal
  s.render(q.query.template);
});

// --- review pass 2: a dot-dot check does not stop an absolute path; it is a guard only
// where the value is then appended under a base with path.join ---
app.get("/view-dotdot-direct", (req, res) => {
  const view = req.query.view;
  if (view.includes("..")) return res.status(400).end();
  // an absolute view path contains no dot-dot
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(view);
});
app.get("/view-dotdot-joined", (req, res) => {
  const view = req.query.view;
  if (view.includes("..")) return res.status(400).end();
  // ok: vygl.javascript.express.render-view-traversal
  res.render(path.join("pages", view));
});

// --- review pass 3: a prefix check against a bare separator holds for every absolute
// path, so it contains nothing (safe twin: the `guarded` case above, checked against the base directory) ---
app.get("/view-trivial-prefix", (req, res) => {
  const viewFile = path.normalize(req.query.view);
  if (!viewFile.startsWith("/")) return res.status(400).end();
  // ruleid: vygl.javascript.express.render-view-traversal
  res.render(viewFile);
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.express.render-view-traversal
  s.render(q.query.template);
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.express.render-view-traversal
  done.render(job.query.template);
}));
