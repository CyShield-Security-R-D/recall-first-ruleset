const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/options", (req, res) => {
  const opts = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, req.body);
  res.json(opts);
});

app.post("/config", (req, res) => {
  const cfg = { retries: 3 };
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaults(cfg, req.query);
  res.json(cfg);
});

app.post("/import", (req, res) => {
  const parsed = JSON.parse(req.rawBody);
  const dst = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(dst, parsed);
  res.json(dst);
});

const { defaultsDeep } = require("lodash");
app.post("/d2", (req, res) => {
  const dst = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  defaultsDeep(dst, req.body.opts);
  res.json(dst);
});

app.post("/safe", (req, res) => {
  const opts = {};
  const clean = { retries: Number(req.body.retries) };
  // ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, clean);
  res.json(opts);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { retries: 3 } };
// ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
const bootstrap = _.defaultsDeep({}, staticCfg.body);

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
    _.defaultsDeep({}, comment.body);
    return index;
  });
}

app.post("/audit-not-lodash", (req, res) => {
  // the request body is only the TARGET; `settings.defaults` is not lodash
  // ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(req.body, DEFAULTS); settings.defaults(base, req.body);
  res.end();
});

function loadConfig(file) {
  // JSON.parse of a local file is reported by proto-pollution-jsonparse-merge, not here
  const cfg = JSON.parse(fs.readFileSync(file, "utf8"));
  // ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
  return _.defaultsDeep({}, cfg);
}

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  const opts = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, q.body);
  s.json(opts);
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  const opts = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, q.body);
  s.json(opts);
});

// --- review pass 2: lodash reached through the global object ---
app.post("/review-global-alias", requireLogin, (q, s) => {
  const opts = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  window._.defaultsDeep(opts, q.body);
  s.json(opts);
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  const opts = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, q.body);
  s.json(opts);
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  const opts = {};
  // ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, job.body);
  done.json(opts);
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  const opts = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, payload);
  return opts;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  const opts = {};
  // ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, payload);
  return opts;
});
