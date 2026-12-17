const _ = require("lodash");
const qs = require("qs");
const express = require("express");
const app = express();

app.get("/prefs", (req, res) => {
  const prefs = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, req.cookies);
  res.json(prefs);
});

app.get("/hdr", (req, res) => {
  const ctx = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.defaultsDeep(ctx, req.headers);
  res.json(ctx);
});

app.get("/raw", (req, res) => {
  const parsed = qs.parse(req.url.split("?")[1]);
  const out = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(out, parsed);
  res.json(out);
});

function buildSafePrefs() {
  const prefs = {};
  // ok: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, { theme: "dark", locale: "en-US" });
  return prefs;
}

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { headers: { "x-theme": "dark" } };
// ok: vygl.javascript.lodash.proto-pollution-extra-sources
const bootstrap = _.merge({}, staticCfg.headers);

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.proto-pollution-extra-sources
    _.merge({}, comment.headers);
    return index;
  });
}

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  const prefs = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, q.cookies);
  s.json(prefs);
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  const prefs = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, q.cookies);
  s.json(prefs);
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  const prefs = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, q.cookies);
  s.json(prefs);
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  const prefs = {};
  // ok: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, job.cookies);
  done.json(prefs);
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const prefs = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, event.headers['x-prefs']);
  return prefs;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const prefs = {};
  // ok: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, event.headers['x-prefs']);
  return prefs;
});
