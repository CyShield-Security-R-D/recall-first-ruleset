// --- review pass 2: an inline route registration is framework evidence even
// before/without an express import (route modules that receive `app`) ---
module.exports.mount = function (app) {
  app.post("/review-gate", requireLogin, (q, s) => {
    // ruleid: vygl.javascript.express.nosql-injection
    Users.find(q.query).toArray((e, rows) => s.json(rows));
  });
};

const express = require("express");
const app = express();
app.use(express.json());

const Users = db.collection("users");

app.post("/login", (req, res) => {
  // ruleid: vygl.javascript.express.nosql-injection
  Users.findOne({ user: req.body.user, pass: req.body.pass }, (e, u) => {
    res.json(u);
  });
});

app.get("/search", (req, res) => {
  // ruleid: vygl.javascript.express.nosql-injection
  Users.find(req.query).toArray((e, rows) => res.json(rows));
});

app.post("/safe", (req, res) => {
  // ok: vygl.javascript.express.nosql-injection
  Users.findOne({ user: String(req.body.user) }, (e, u) => res.json(u));
});

// Strapi-style service method (NOT an Express handler): request data never
// flows here, so the rule must not fire.
const resetPasswordByEmail = async (email, attributes) => {
  // ok: vygl.javascript.express.nosql-injection
  const user = await strapi.db.query("admin::user").findOne({ where: { email } });
  // ok: vygl.javascript.express.nosql-injection
  return strapi.db.query("admin::user").update({ where: { id: user.id }, data: attributes });
};

// --- precision audit ---
// A two-parameter callback is not an Express handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.express.nosql-injection
    Users.findOne({ text: comment.body });
    return index;
  });
}

app.post("/pick", (req, res) => {
  // Array.prototype.find on a request array: the tainted value is the receiver,
  // the argument is a callback, no query document is built.
  // ok: vygl.javascript.express.nosql-injection
  const first = req.body.items.find((it) => it.selected);
  // ok: vygl.javascript.express.nosql-injection
  const second = req.body.items.find(function (it) { return it.id === 2; });
  res.json([first, second]);
});

app.post("/update-doc", (req, res) => {
  // the update document carries operators as well
  // ruleid: vygl.javascript.express.nosql-injection
  Users.updateOne({ _id: SESSION_USER }, req.body, () => res.end());
});

app.post("/find-by-filter", (req, res) => {
  // ruleid: vygl.javascript.express.nosql-injection
  Users.find({ name: req.body.name }, { limit: 10 }).toArray((e, rows) => res.json(rows));
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.express.nosql-injection
  Users.find(q.query).toArray((e, rows) => s.json(rows));
});

// --- review pass 2: inline registration, parameters not called req/res ---
app.post("/review-inline", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.express.nosql-injection
  Users.find(q.query).toArray((e, rows) => s.json(rows));
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.express.nosql-injection
  Users.find(q.query).toArray((e, rows) => s.json(rows));
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.express.nosql-injection
  Users.find(job.query).toArray((e, rows) => done.json(rows));
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.express.nosql-injection
  const u = await Users.findOne({ user: payload.user, pass: payload.pass });
  return u;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.express.nosql-injection
  const u = await Users.findOne({ user: payload.user, pass: payload.pass });
  return u;
});
