const express = require("express");
const sql = require("mssql");
const app = express();

app.get("/user/:id", async (req, res) => {
  const pool = await sql.connect(config);
  const request = pool.request();
  // ruleid: vygl.javascript.mssql.request-query-injection
  const result = await request.query("SELECT * FROM users WHERE id = " + req.params.id);
  res.json(result.recordset);
});

app.post("/search", async (req, res) => {
  const request = new sql.Request();
  // ruleid: vygl.javascript.mssql.request-query-injection
  const result = await request.query(`SELECT * FROM products WHERE name = '${req.body.name}'`);
  res.json(result.recordset);
});

app.post("/create-table", async (req, res) => {
  const request = new sql.Request();
  // ruleid: vygl.javascript.mssql.request-query-injection
  await request.batch("CREATE TABLE " + req.body.name + " (id int)");
  res.end();
});

app.get("/safe", async (req, res) => {
  const request = new sql.Request();
  request.input("id", sql.Int, req.params.id);
  // ok: vygl.javascript.mssql.request-query-injection
  const result = await request.query("SELECT * FROM users WHERE id = @id");
  res.json(result.recordset);
});

app.get("/safe-static", async (req, res) => {
  const request = new sql.Request();
  // ok: vygl.javascript.mssql.request-query-injection
  const result = await request.query("SELECT count(*) FROM users");
  res.json(result.recordset);
});

app.get("/safe-num", async (req, res) => {
  const request = new sql.Request();
  // ok: vygl.javascript.mssql.request-query-injection
  const result = await request.query("SELECT * FROM users WHERE id = " + Number(req.params.id));
  res.json(result.recordset);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
const staticReq = new sql.Request();
// ok: vygl.javascript.mssql.request-query-injection
const bootstrap = staticReq.query("SELECT * FROM users WHERE id = " + staticCfg.query.id);

module.exports = app;
