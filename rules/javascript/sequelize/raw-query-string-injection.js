const express = require("express");
const { Sequelize, QueryTypes } = require("sequelize");
const app = express();
const sequelize = new Sequelize("postgres://localhost/app");

app.get("/users", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.raw-query-string-injection
  const rows = await sequelize.query("SELECT * FROM users WHERE id = " + req.query.id);
  res.json(rows);
});

app.post("/search", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.raw-query-string-injection
  const rows = await sequelize.query(`SELECT * FROM products WHERE name = '${req.body.name}'`, {
    type: QueryTypes.SELECT,
  });
  res.json(rows);
});

app.get("/safe-replacements", async (req, res) => {
  // ok: vygl.javascript.sequelize.raw-query-string-injection
  const rows = await sequelize.query("SELECT * FROM users WHERE id = :id", {
    replacements: { id: req.query.id },
    type: QueryTypes.SELECT,
  });
  res.json(rows);
});

app.get("/safe-bind", async (req, res) => {
  // ok: vygl.javascript.sequelize.raw-query-string-injection
  const rows = await sequelize.query("SELECT * FROM users WHERE id = $1", {
    bind: [req.query.id],
    type: QueryTypes.SELECT,
  });
  res.json(rows);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.sequelize.raw-query-string-injection
  const rows = await sequelize.query("SELECT * FROM users WHERE id = " + Number(req.query.id));
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.sequelize.raw-query-string-injection
const bootstrap = sequelize.query("SELECT * FROM users WHERE id = " + staticCfg.query.id);

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.sequelize.raw-query-string-injection
    const rows = await sequelize.query("SELECT * FROM users WHERE id = " + record.query.id);
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.sequelize.raw-query-string-injection
  const rows = await sequelize.query(`SELECT * FROM products WHERE name = '${event.body.name}'`, {
    type: QueryTypes.SELECT,
  });
  context.json(rows);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.sequelize.raw-query-string-injection
  const rows = await sequelize.query(`SELECT * FROM products WHERE name = '${event.body.name}'`, {
    type: QueryTypes.SELECT,
  });
  context.json(rows);
  });
}
