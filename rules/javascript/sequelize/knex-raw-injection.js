const express = require("express");
const knex = require("knex")({ client: "pg" });
const app = express();

app.get("/users", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex.raw("SELECT * FROM users WHERE id = " + req.query.id);
  res.json(rows);
});

app.get("/where", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex("users").whereRaw(`name = '${req.body.name}'`);
  res.json(rows);
});

app.get("/order", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex("users").orderByRaw(req.query.sort);
  res.json(rows);
});

app.get("/orwhere", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex("users").orWhereRaw("name = '" + req.query.name + "'");
  res.json(rows);
});

app.get("/having", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex("users").havingRaw("count(*) > " + req.query.min);
  res.json(rows);
});

app.get("/groupby", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex("users").groupByRaw(req.query.cols);
  res.json(rows);
});

app.get("/join", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex("users").joinRaw("JOIN " + req.query.tbl + " ON 1=1");
  res.json(rows);
});

app.get("/from", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex.select("*").fromRaw(req.query.tbl);
  res.json(rows);
});

app.get("/header", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex.raw("SELECT * FROM t WHERE tok = '" + req.get("x-token") + "'");
  res.json(rows);
});

app.get("/safe-raw", async (req, res) => {
  // ok: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex.raw("SELECT * FROM users WHERE id = ?", [req.query.id]);
  res.json(rows);
});

app.get("/safe-where", async (req, res) => {
  // ok: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex("users").whereRaw("name = :name", { name: req.body.name });
  res.json(rows);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.sequelize.knex-raw-injection
  const rows = await knex.raw("SELECT * FROM users WHERE id = " + Number(req.query.id));
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.sequelize.knex-raw-injection
const bootstrap = knex.raw("SELECT * FROM users WHERE id = " + staticCfg.query.id);
