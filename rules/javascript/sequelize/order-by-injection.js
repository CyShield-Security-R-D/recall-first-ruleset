const express = require("express");
const User = require("./models/user");
const app = express();

const ALLOWED = { name: "name", created: "created_at" };

app.get("/users", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.order-by-injection
  const users = await User.findAll({ order: req.query.sort });
  res.json(users);
});

app.get("/grouped", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.order-by-injection
  const users = await User.findAll({ group: req.query.by });
  res.json(users);
});

app.get("/safe", async (req, res) => {
  const column = ALLOWED[req.query.sort] || "created_at";
  // ok: vygl.javascript.sequelize.order-by-injection
  const users = await User.findAll({ order: [[column, "ASC"]] });
  res.json(users);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { sort: "name" } };
// ok: vygl.javascript.sequelize.order-by-injection
const bootstrap = User.findAll({ order: staticCfg.query.sort });

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.sequelize.order-by-injection
    const users = await User.findAll({ order: record.query.sort });
  });
}

// Koa middleware: `ctx.query` / `ctx.params` are request data just like
// Express `req.query` / `req.params`.
const vyglKoaMiddleware = async (ctx, next) => {
  // ruleid: vygl.javascript.sequelize.order-by-injection
  User.findAll({ order: [[ctx.query.target, "ASC"]] });
  await next();
};

// A two-parameter callback whose first parameter is neither a request nor a
// context object.
function vyglNotAContext(jobs) {
  jobs.forEach(async (job, done) => {
    // ok: vygl.javascript.sequelize.order-by-injection
    User.findAll({ order: [[job.query.target, "ASC"]] });
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const { sort } = JSON.parse(event.body);
  // ruleid: vygl.javascript.sequelize.order-by-injection
  const users = await User.findAll({ order: sort });
  return { statusCode: 200 };
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
    // ok: vygl.javascript.sequelize.order-by-injection
    const users = await User.findAll({ order: event.body.sort });
  });
}
