const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/render", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= greet() %>", { imports: req.body.imports });
  res.send(compiled({}));
});

app.get("/v", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= data.x %>", { variable: req.query.varName });
  res.send(compiled({ x: 1 }));
});

const { template } = require("lodash");
app.post("/src", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = template("<%= x %>", { sourceURL: req.body.src });
  res.send(compiled({ x: 1 }));
});

app.post("/safe", (req, res) => {
  // ok: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= data.name %>", { variable: "data" });
  res.send(compiled({ name: String(req.body.name) }));
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { imports: {} } };
// ok: vygl.javascript.lodash.template-dynamic-imports
const bootstrap = _.template("<%= greet() %>", { imports: staticCfg.body.imports });

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.template-dynamic-imports
    _.template("<%= a %>", { imports: comment.body });
    return index;
  });
}

app.post("/audit-not-lodash", (req, res) => {
  // `template` on a mailer is not lodash
  // ok: vygl.javascript.lodash.template-dynamic-imports
  mailer.template("welcome", req.body.vars);
  res.end();
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= greet() %>", { imports: q.body.imports });
  s.send(compiled({}));
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= greet() %>", { imports: q.body.imports });
  s.send(compiled({}));
});

// --- review pass 2: lodash reached through the global object ---
app.post("/review-global-alias", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = window._.template("<%= greet() %>", { imports: q.body.imports });
  s.send(compiled({}));
});

// --- review pass 2: underscore's template() compiles to code exactly like lodash's ---
const us = require("underscore");
app.post("/review-underscore", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = us.template("<%= greet() %>", { imports: q.body.imports });
  s.send(compiled({}));
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= greet() %>", { imports: q.body.imports });
  s.send(compiled({}));
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= greet() %>", { imports: job.body.imports });
  done.send(compiled({}));
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= greet() %>", { imports: payload.imports });
  return compiled({});
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= greet() %>", { imports: payload.imports });
  return compiled({});
});
