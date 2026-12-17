const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/call", (req, res) => {
  const target = buildService();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const result = _.invoke(target, req.body.method, req.body.args);
  res.json({ result });
});

app.get("/batch", (req, res) => {
  const items = loadItems();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const out = _.invokeMap(items, req.query.fn);
  res.json(out);
});

const { invoke } = require("lodash");
app.post("/call2", (req, res) => {
  const target = buildService();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const result = invoke(target, req.params.action);
  res.json({ result });
});

app.post("/call-safe", (req, res) => {
  const target = buildService();
  // ok: vygl.javascript.lodash.invoke-user-path
  const result = _.invoke(target, "refresh");
  res.json({ result });
});

function buildService() {
  return { reset() {}, refresh() {} };
}
function loadItems() {
  return [];
}

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { method: "refresh" } };
// ok: vygl.javascript.lodash.invoke-user-path
const bootstrap = _.invoke(buildService(), staticCfg.body.method);

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.invoke-user-path
    _.invoke(api, comment.body.method);
    return index;
  });
}

app.post("/audit-not-lodash", (req, res) => {
  // `invoke` on an RPC client is not lodash
  // ok: vygl.javascript.lodash.invoke-user-path
  rpcClient.invoke(service, req.body.method);
  res.end();
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  const target = buildService();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const result = _.invoke(target, q.body.method, q.body.args);
  s.json({ result });
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  const target = buildService();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const result = _.invoke(target, q.body.method, q.body.args);
  s.json({ result });
});

// --- review pass 2: lodash reached through the global object ---
app.post("/review-global-alias", requireLogin, (q, s) => {
  const target = buildService();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const result = window._.invoke(target, q.body.method, q.body.args);
  s.json({ result });
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  const target = buildService();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const result = _.invoke(target, q.body.method, q.body.args);
  s.json({ result });
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  const target = buildService();
  // ok: vygl.javascript.lodash.invoke-user-path
  const result = _.invoke(target, job.body.method, job.body.args);
  done.json({ result });
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` (body already parsed by a middleware such as middy) ---
exports.lambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.lodash.invoke-user-path
  return _.invoke(buildService(), event.body.method, []);
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.lodash.invoke-user-path
  return _.invoke(buildService(), event.body.method, []);
});
