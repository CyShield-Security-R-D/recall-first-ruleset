const express = require("express");
const mysql = require("mysql2");
const app = express();
const conn = mysql.createConnection(config);

app.get("/sorted", (req, res) => {
  // ruleid: vygl.javascript.mysql.format-identifier-injection
  const q = mysql.format("SELECT * FROM users ORDER BY " + req.query.sort, []);
  conn.query(q, (e, rows) => res.json(rows));
});

app.get("/sorted-tpl", (req, res) => {
  // ruleid: vygl.javascript.mysql.format-identifier-injection
  const q = mysql.format(`SELECT * FROM users WHERE ${req.query.col} = ?`, [req.query.v]);
  conn.query(q, (e, rows) => res.json(rows));
});

app.get("/escapeid", (req, res) => {
  // ruleid: vygl.javascript.mysql.format-identifier-injection
  conn.query("SELECT * FROM t ORDER BY " + conn.escapeId(req.query.col) + " " + req.query.dir);
});

app.get("/escapeid-tpl", (req, res) => {
  // ruleid: vygl.javascript.mysql.format-identifier-injection
  conn.execute(`SELECT ${conn.escapeId(req.query.col)} FROM t WHERE x = ${req.query.x}`);
});

app.get("/safe-format", (req, res) => {
  // ok: vygl.javascript.mysql.format-identifier-injection
  const q = mysql.format("SELECT * FROM users WHERE id = ?", [req.query.id]);
  conn.query(q, (e, rows) => res.json(rows));
});

// `.format()` on receivers that have nothing to do with SQL.
app.get("/not-sql-format", (req, res) => {
  // ok: vygl.javascript.mysql.format-identifier-injection
  const line = util.format("user=" + req.query.user, 1);
  // ok: vygl.javascript.mysql.format-identifier-injection
  const day = moment(req.query.d).format("YYYY" + req.query.sep + "MM");
  // ok: vygl.javascript.mysql.format-identifier-injection
  const label = fmt.format(`${req.query.n} items`);
  res.json({ line, day, label });
});

// A connection handle keeps the sink.
app.get("/pool-format", (req, res) => {
  // ruleid: vygl.javascript.mysql.format-identifier-injection
  const q = pool.format("SELECT * FROM users ORDER BY " + req.query.sort, []);
  pool.query(q, (e, rows) => res.json(rows));
});

// A SQL helper object re-exporting the driver's format().
app.get("/helper-format", (req, res) => {
  // ruleid: vygl.javascript.mysql.format-identifier-injection
  const q = sqlHelper.format("SELECT " + req.query.cols + " FROM users", []);
  pool.query(q, (e, rows) => res.json(rows));
});

module.exports = app;
