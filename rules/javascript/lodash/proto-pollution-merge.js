const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/profile", (req, res) => {
  const target = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, req.body);
  res.json(target);
});

app.post("/settings", (req, res) => {
  const config = loadDefaults();
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.mergeWith(config, req.query, customizer);
  res.json(config);
});

app.post("/import", (req, res) => {
  const parsed = JSON.parse(req.rawBody);
  const out = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.merge(out, parsed);
  res.json(out);
});

// Destructured import style.
const { merge } = require("lodash");
app.post("/merge2", (req, res) => {
  const dst = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  merge(dst, req.body.preferences);
  res.json(dst);
});

app.post("/safe", (req, res) => {
  const target = {};
  const clean = { theme: String(req.body.theme), lang: String(req.body.lang) };
  // ok: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, clean);
  res.json(target);
});

function loadDefaults() {
  return { theme: "light" };
}
function customizer(a, b) {
  return b;
}

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { theme: "dark" } };
// ok: vygl.javascript.lodash.proto-pollution-merge
const bootstrap = _.merge({}, staticCfg.body);

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.proto-pollution-merge
    _.merge({}, comment.body);
    return index;
  });
}

app.post("/audit-not-lodash", (req, res) => {
  // the request body is only the TARGET; `store.merge` is not lodash
  // ok: vygl.javascript.lodash.proto-pollution-merge
  _.merge(req.body, DEFAULTS); store.merge(base, req.body);
  res.end();
});

function loadConfig(file) {
  // JSON.parse of a local file is reported by proto-pollution-jsonparse-merge, not here
  const cfg = JSON.parse(fs.readFileSync(file, "utf8"));
  // ok: vygl.javascript.lodash.proto-pollution-merge
  return _.merge({}, cfg);
}

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  const target = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, q.body);
  s.json(target);
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  const target = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, q.body);
  s.json(target);
});

// --- review pass 2: lodash reached through the global object ---
app.post("/review-global-alias", requireLogin, (q, s) => {
  const target = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  window._.merge(target, q.body);
  s.json(target);
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  const target = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, q.body);
  s.json(target);
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  const target = {};
  // ok: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, job.body);
  done.json(target);
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  const target = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, payload);
  return target;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  const target = {};
  // ok: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, payload);
  return target;
});
