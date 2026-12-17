const express = require("express");
const pgp = require("pg-promise")();
const db = pgp("postgres://localhost/app");
const app = express();

app.get("/any", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT * FROM users WHERE id = " + req.query.id);
  res.json(rows);
});

app.get("/one", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const row = await db.one(`SELECT * FROM users WHERE name = '${req.params.name}'`);
  res.json(row);
});

app.get("/none", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  await db.none("DELETE FROM users WHERE id = " + req.body.id);
  res.end();
});

app.get("/manyOrNone", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.manyOrNone("SELECT * FROM t WHERE c = " + req.query.c);
  res.json(rows);
});

app.get("/result", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const r = await db.result("UPDATE t SET x = " + req.body.x);
  res.json(r);
});

app.get("/slonik-unsafe", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const rows = await pool.query(sql.unsafe("SELECT * FROM t WHERE c = " + req.query.c));
  res.json(rows);
});

app.get("/objection-whereraw", async (req, res) => {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection
  const rows = await User.query().whereRaw("name = '" + req.query.name + "'");
  res.json(rows);
});

app.get("/safe-positional", async (req, res) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT * FROM users WHERE id = $1", [req.query.id]);
  res.json(rows);
});

app.get("/safe-named", async (req, res) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT * FROM users WHERE id = ${id}", { id: req.query.id });
  res.json(rows);
});

app.get("/safe-static", async (req, res) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT count(*) FROM users");
  res.json(rows);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.pg-promise.raw-query-injection
  const rows = await db.any("SELECT * FROM users WHERE id = " + Number(req.query.id));
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.pg-promise.raw-query-injection
const bootstrap = db.any("SELECT * FROM users WHERE id = " + staticCfg.query.id);

module.exports = app;
