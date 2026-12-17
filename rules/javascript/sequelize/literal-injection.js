const express = require("express");
const { Sequelize } = require("sequelize");
const User = require("./models/user");
const app = express();

app.get("/sorted", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ order: Sequelize.literal(req.query.sort) });
  res.json(users);
});

app.get("/computed", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  const cond = Sequelize.literal("score > " + req.query.min);
  const users = await User.findAll({ where: cond });
  res.json(users);
});

app.get("/col", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  const c = Sequelize.col(req.query.column);
  res.json(c);
});

app.get("/fn", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  const c = Sequelize.fn("MAX", req.query.column);
  res.json(c);
});

app.get("/safe-literal", async (req, res) => {
  // ok: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ order: Sequelize.literal("created_at DESC") });
  res.json(users);
});

app.get("/safe-where", async (req, res) => {
  // ok: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ where: { score: req.query.min } });
  res.json(users);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ order: Sequelize.literal("score > " + Number(req.query.min)) });
  res.json(users);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { sort: "created_at DESC" } };
// ok: vygl.javascript.sequelize.literal-injection
const bootstrap = User.findAll({ order: Sequelize.literal(staticCfg.query.sort) });

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.sequelize.literal-injection
    const users = await User.findAll({ order: Sequelize.literal(record.query.sort) });
  });
}

// Koa middleware: `ctx.query` / `ctx.params` are request data just like
// Express `req.query` / `req.params`.
const vyglKoaMiddleware = async (ctx, next) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  User.findAll({ where: sequelize.literal("name = '" + ctx.query.target + "'") });
  await next();
};

// A two-parameter callback whose first parameter is neither a request nor a
// context object.
function vyglNotAContext(jobs) {
  jobs.forEach(async (job, done) => {
    // ok: vygl.javascript.sequelize.literal-injection
    User.findAll({ where: sequelize.literal("name = '" + job.query.target + "'") });
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const { sort } = JSON.parse(event.body);
  // ruleid: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ order: Sequelize.literal(sort) });
  return { statusCode: 200 };
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
    // ok: vygl.javascript.sequelize.literal-injection
    const users = await User.findAll({ order: Sequelize.literal(event.body.sort) });
  });
}
