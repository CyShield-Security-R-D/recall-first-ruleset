// Semantic tests for vygl.typescript.mysql.query-injection (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
import express from "express";
import mysql from "mysql2/promise";

const app = express();
const pool = mysql.createPool({ host: "db" });

app.get("/users", async (req, res) => {
  // ruleid: vygl.typescript.mysql.query-injection
  const [rows] = await pool.query("SELECT * FROM users WHERE name = '" + req.query.name + "'");
  res.json(rows);
});

app.post("/orders", async (req, res) => {
  const conn = await pool.getConnection();
  // ruleid: vygl.typescript.mysql.query-injection
  await conn.execute(`UPDATE orders SET note = '${req.body.note}' WHERE id = 1`);
  res.sendStatus(204);
});

app.get("/param", async (req, res) => {
  // ok: vygl.typescript.mysql.query-injection
  const [rows] = await pool.execute("SELECT * FROM users WHERE id = ?", [req.query.id]);
  res.json(rows);
});

app.get("/number", async (req, res) => {
  const id = Number(req.query.id);
  // ok: vygl.typescript.mysql.query-injection
  const [rows] = await pool.query("SELECT * FROM users WHERE id = " + id);
  res.json(rows);
});

app.get("/options-object", async (req, res) => {
  // todook: vygl.typescript.mysql.query-injection
  const [rows] = await pool.query({ sql: "SELECT * FROM users WHERE id = ?", values: [req.query.id] });
  res.json(rows);
});

app.get("/escaped", async (req, res) => {
  // todook: vygl.typescript.mysql.query-injection
  const [rows] = await pool.query("SELECT * FROM users WHERE name = " + pool.escape(req.query.name));
  res.json(rows);
});

app.get("/health", async (_req, res) => {
  // ok: vygl.typescript.mysql.query-injection
  res.json((await pool.query("SELECT 1"))[0]);
});
