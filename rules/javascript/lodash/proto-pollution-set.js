const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/set", (req, res) => {
  const obj = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, req.body.path, req.body.value);
  res.json(obj);
});

app.post("/setwith", (req, res) => {
  const obj = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.setWith(obj, req.query.key, "x", Object);
  res.json(obj);
});

app.put("/update", (req, res) => {
  const state = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.update(state, req.params.field, () => Date.now());
  res.json(state);
});

const { set } = require("lodash");
app.post("/set2", (req, res) => {
  const doc = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  set(doc, req.body.pointer, req.body.data);
  res.json(doc);
});

app.post("/set-safe", (req, res) => {
  const obj = {};
  // ok: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, "user.profile.name", req.body.value);
  res.json(obj);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { path: "user.profile.name" } };
// ok: vygl.javascript.lodash.proto-pollution-set
const bootstrap = _.set({}, staticCfg.body.path, 1);

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.proto-pollution-set
    _.set(target, comment.body.path, 1);
    return index;
  });
}

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  const obj = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, q.body.path, q.body.value);
  s.json(obj);
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  const obj = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, q.body.path, q.body.value);
  s.json(obj);
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  const obj = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, q.body.path, q.body.value);
  s.json(obj);
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  const obj = {};
  // ok: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, job.body.path, job.body.value);
  done.json(obj);
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  const obj = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, payload.path, payload.value);
  return obj;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  const obj = {};
  // ok: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, payload.path, payload.value);
  return obj;
});
