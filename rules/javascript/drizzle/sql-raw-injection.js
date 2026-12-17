const express = require("express");
const { sql } = require("drizzle-orm");
const { db } = require("./db");
const app = express();

app.get("/users", async (req, res) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + req.query.id));
  res.json(rows);
});

app.get("/order", async (req, res) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const frag = sql.raw(`ORDER BY ${req.query.sort}`);
  const rows = await db.execute(sql`SELECT * FROM users ${frag}`);
  res.json(rows);
});

app.get("/run", async (req, res) => {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.run(sql.raw("SELECT * FROM t WHERE c = " + req.params.c));
  res.json(rows);
});

app.get("/safe-tagged", async (req, res) => {
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql`SELECT * FROM users WHERE id = ${req.query.id}`);
  res.json(rows);
});

app.get("/safe-static-raw", async (req, res) => {
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT count(*) FROM users"));
  res.json(rows);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.drizzle.sql-raw-injection
  const rows = await db.execute(sql.raw("SELECT * FROM users WHERE id = " + Number(req.query.id)));
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.drizzle.sql-raw-injection
const bootstrap = db.execute(sql.raw("SELECT * FROM users WHERE id = " + staticCfg.query.id));

module.exports = app;
