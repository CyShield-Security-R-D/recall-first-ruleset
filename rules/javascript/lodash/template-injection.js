const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/render", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(req.body.template);
  res.send(compiled({ name: "world" }));
});

app.get("/preview", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(req.query.tpl, { variable: "data" });
  res.send(compiled({}));
});

app.post("/email", (req, res) => {
  const body = req.body.subjectTemplate;
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(body);
  res.send(compiled(req.body.vars));
});

const { template } = require("lodash");
app.post("/render2", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = template(req.body.tpl);
  res.send(compiled({}));
});

const GREETING = "Hello, <%= user.name %>!";
app.post("/safe", (req, res) => {
  // ok: vygl.javascript.lodash.template-injection
  const compiled = _.template(GREETING);
  res.send(compiled({ user: { name: String(req.body.name) } }));
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { template: "<%= x %>" } };
// ok: vygl.javascript.lodash.template-injection
const bootstrap = _.template(staticCfg.body.template);

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.template-injection
    _.template(comment.body);
    return index;
  });
}

app.post("/audit-not-lodash", (req, res) => {
  // `template` on a mailer is not lodash
  // ok: vygl.javascript.lodash.template-injection
  mailer.template(req.body.name);
  res.end();
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(q.body.template);
  s.send(compiled({ name: "world" }));
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(q.body.template);
  s.send(compiled({ name: "world" }));
});

// --- review pass 2: lodash reached through the global object ---
app.post("/review-global-alias", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = window._.template(q.body.template);
  s.send(compiled({ name: "world" }));
});

// --- review pass 2: underscore's template() compiles to code exactly like lodash's ---
const us = require("underscore");
app.post("/review-underscore", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = us.template(q.body.template);
  s.send(compiled({ name: "world" }));
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(q.body.template);
  s.send(compiled({ name: "world" }));
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.lodash.template-injection
  const compiled = _.template(job.body.template);
  done.send(compiled({ name: "world" }));
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(payload.template);
  return compiled({ name: "world" });
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.lodash.template-injection
  const compiled = _.template(payload.template);
  return compiled({ name: "world" });
});
