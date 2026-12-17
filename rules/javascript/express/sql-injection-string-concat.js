const express = require("express");
const mysql = require("mysql2");
const Database = require("better-sqlite3");
const app = express();
const db = mysql.createPool({ host: "localhost" });
const sqlite = new Database("app.db");

app.get("/user", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT * FROM users WHERE id = " + req.query.id, (e, rows) => {
    res.json(rows);
  });
});

app.post("/search", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  db.query(`SELECT * FROM products WHERE name = '${req.body.name}'`, (e, r) => {
    res.json(r);
  });
});

app.post("/exec", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  db.execute("SELECT * FROM users WHERE name = '" + req.body.name + "'", (e, r) => res.json(r));
});

app.get("/header", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT * FROM t WHERE tok = '" + req.get("x-token") + "'");
});

app.get("/cookie", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  db.query(`SELECT * FROM sessions WHERE sid = '${req.cookies.sid}'`);
});

app.get("/prepare", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  const stmt = sqlite.prepare("SELECT * FROM users WHERE id = " + req.params.id);
  res.json(stmt.all());
});

app.get("/sqlite-get", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  res.json(sqlite.get(`SELECT * FROM users WHERE name = '${req.query.name}'`));
});

app.post("/sqlite-exec", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  sqlite.exec("DROP TABLE " + req.body.table);
  res.end();
});

app.get("/oracle", async (req, res) => {
  const conn = await oracledb.getConnection();
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  const r = await conn.execute("SELECT * FROM emp WHERE id = " + req.query.id);
  res.json(r.rows);
});

app.get("/oracle-many", async (req, res) => {
  const conn = await oracledb.getConnection();
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  await conn.executeMany("INSERT INTO t VALUES (" + req.body.v + ")", []);
});

app.get("/mssql", async (req, res) => {
  const request = pool.request();
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  const r = await request.query("SELECT * FROM emp WHERE id = " + req.query.id);
  res.json(r.recordset);
});

app.get("/mssql-batch", async (req, res) => {
  const request = pool.request();
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  await request.batch("CREATE TABLE " + req.body.name + " (id int)");
});

app.get("/knex-raw", async (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  const r = await knex.raw("SELECT * FROM t WHERE c = " + req.query.c);
  res.json(r);
});

app.get("/knex-whereRaw", async (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  const r = await knex("t").whereRaw("name = '" + req.query.name + "'");
  res.json(r);
});

app.get("/knex-orderByRaw", async (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  const r = await knex("t").orderByRaw(req.query.sort);
  res.json(r);
});

app.get("/knex-joinRaw", async (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  const r = await knex("t").joinRaw("JOIN " + req.query.tbl + " ON 1=1");
  res.json(r);
});

app.get("/prisma-unsafe", async (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  const r = await prisma.$queryRawUnsafe("SELECT * FROM t WHERE c = " + req.query.c);
  res.json(r);
});

app.get("/prisma-exec-unsafe", async (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  await prisma.$executeRawUnsafe("DELETE FROM t WHERE id = " + req.params.id);
});

app.get("/sqlite-each", async (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  sqlite.each("SELECT * FROM t WHERE c = " + req.query.c, () => {});
});

app.get("/safe", (req, res) => {
  // ok: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT * FROM users WHERE id = ?", [req.query.id], (e, rows) => {
    res.json(rows);
  });
});

app.get("/safe-static", (req, res) => {
  // ok: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT count(*) FROM users");
});

// Strapi-style migration helper: NOT an Express (req,res) handler.
// strapi.db.metadata.get(uid) must NOT be treated as a request source,
// even when its result flows into a raw query builder sink.
function copyPublishedToDraft({ db, trx, uid }) {
  // ok: vygl.javascript.express.sql-injection-string-concat
  const meta = strapi.db.query(uid).execute();
  // ok: vygl.javascript.express.sql-injection-string-concat
  const cols = db.metadata.get(uid);
  // ok: vygl.javascript.express.sql-injection-string-concat
  return trx.raw("SELECT * FROM " + meta.tableName + " WHERE c = " + cols.name);
}
