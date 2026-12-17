const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/zip", (req, res) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(req.body.paths, req.body.values);
  res.json(out);
});

app.post("/zip-query", (req, res) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(req.query.keys, ["v"]);
  res.json(out);
});

const { zipObjectDeep } = require("lodash");
app.post("/zip2", (req, res) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = zipObjectDeep(req.body.fields, req.body.vals);
  res.json(out);
});

app.post("/zip-safe", (req, res) => {
  const fixed = ["user.name", "user.email"];
  // ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(fixed, [req.body.name, req.body.email]);
  res.json(out);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { paths: ["user.name"] } };
// ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep
const bootstrap = _.zipObjectDeep(staticCfg.body.paths, ["v"]);

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep
    _.zipObjectDeep(comment.body.keys, []);
    return index;
  });
}

app.post("/audit-not-lodash", (req, res) => {
  // a receiver that is not lodash
  // ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  tableUtil.zipObjectDeep(req.body.keys, req.body.values);
  res.end();
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(q.body.paths, q.body.values);
  s.json(out);
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(q.body.paths, q.body.values);
  s.json(out);
});

// --- review pass 2: lodash reached through the global object ---
app.post("/review-global-alias", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = window._.zipObjectDeep(q.body.paths, q.body.values);
  s.json(out);
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(q.body.paths, q.body.values);
  s.json(out);
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(job.body.paths, job.body.values);
  done.json(out);
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  return _.zipObjectDeep(payload.paths, payload.values);
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  return _.zipObjectDeep(payload.paths, payload.values);
});
