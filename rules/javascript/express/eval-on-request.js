// --- review pass 2: an inline route registration is framework evidence even
// before/without an express import (route modules that receive `app`) ---
module.exports.mount = function (app) {
  app.post("/review-gate", requireLogin, (q, s) => {
    // ruleid: vygl.javascript.express.eval-on-request
    const result = eval(q.body.expr);
    s.json({ result });
  });
};

const express = require("express");
const app = express();
app.use(express.json());

app.post("/calc", (req, res) => {
  // ruleid: vygl.javascript.express.eval-on-request
  const result = eval(req.body.expr);
  res.json({ result });
});

app.post("/fn", (req, res) => {
  // ruleid: vygl.javascript.express.eval-on-request
  const f = new Function("x", req.body.code);
  res.json({ out: f(1) });
});

app.post("/safe", (req, res) => {
  // ok: vygl.javascript.express.eval-on-request
  const data = JSON.parse(req.body.payload);
  res.json(data);
});

app.post("/safe-num", (req, res) => {
  // ok: vygl.javascript.express.eval-on-request
  const result = eval("1 + " + Number(req.body.n));
  res.json({ result });
});

// source-shaped access on a NON-request object, outside any handler:
// the old unanchored rule flagged this; the handler-anchored rule must not.
const cfg = loadConfig();
// ok: vygl.javascript.express.eval-on-request
eval(cfg.body.expr);

// --- precision audit ---
// A two-parameter callback is not an Express handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.express.eval-on-request
    eval(comment.body);
    return index;
  });
}

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
app.post("/mw-calc", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.express.eval-on-request
  const result = eval(q.body.expr);
  s.json({ result });
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.express.eval-on-request
  const result = eval(q.body.expr);
  s.json({ result });
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.express.eval-on-request
  const result = eval(q.body.expr);
  s.json({ result });
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.express.eval-on-request
  const result = eval(job.body.expr);
  done.json({ result });
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.express.eval-on-request
  const result = eval(payload.expr);
  return { statusCode: 200, body: String(result) };
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.express.eval-on-request
  const result = eval(payload.expr);
  return { statusCode: 200, body: String(result) };
});
