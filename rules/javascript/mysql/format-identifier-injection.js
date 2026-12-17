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

module.exports = app;
