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
