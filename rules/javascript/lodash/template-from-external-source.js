const _ = require("lodash");
const fs = require("fs");
const express = require("express");
const app = express();

app.get("/themed", (req, res) => {
  const tpl = req.cookies.layout;
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(tpl);
  res.send(compiled({}));
});

app.get("/hdr", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(req.headers["x-template"]);
  res.send(compiled({}));
});

function renderStored(path) {
  const raw = fs.readFileSync(path, "utf8");
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(raw);
  return compiled({});
}

function renderEnv() {
  const tpl = process.env.BANNER_TEMPLATE;
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(tpl);
  return compiled({});
}

const SAFE_TPL = "<p>Welcome <%= name %></p>";
function renderSafe(name) {
  // ok: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(SAFE_TPL);
  return compiled({ name: String(name) });
}

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { headers: { xtpl: "<p><%= x %></p>" } };
// ok: vygl.javascript.lodash.template-from-external-source
const bootstrap = _.template(staticCfg.headers.xtpl);

// --- precision audit ---
// A two-parameter callback is not a request handler: `comment.body` /
// `comment.headers` are fields of a domain object.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.lodash.template-from-external-source
    _.template(comment.headers.tpl);
    return index;
  });
}

app.post("/audit-not-lodash", (req, res) => {
  // `template` on a mailer is not lodash
  // ok: vygl.javascript.lodash.template-from-external-source
  mailer.template(req.headers["x-template"]);
  res.end();
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(q.headers["x-template"]);
  s.send(compiled({}));
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(q.headers["x-template"]);
  s.send(compiled({}));
});

// --- review pass 2: lodash reached through the global object ---
app.post("/review-global-alias", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = window._.template(q.headers["x-template"]);
  s.send(compiled({}));
});

// --- review pass 2: underscore's template() compiles to code exactly like lodash's ---
const us = require("underscore");
app.post("/review-underscore", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = us.template(q.headers["x-template"]);
  s.send(compiled({}));
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(q.headers["x-template"]);
  s.send(compiled({}));
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(job.headers["x-template"]);
  done.send(compiled({}));
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(event.headers['x-layout']);
  return compiled({});
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(event.headers['x-layout']);
  return compiled({});
});
