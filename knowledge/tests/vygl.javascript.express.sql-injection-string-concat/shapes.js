// Semantic tests for vygl.javascript.express.sql-injection-string-concat (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
const express = require("express");
const Database = require("better-sqlite3");
const db = require("./db");

const app = express();
const sqlite = new Database("app.db");

app.get("/users", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT * FROM users WHERE name = '" + req.query.name + "'", (err, rows) => res.json(rows));
});

app.get("/items", (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  res.json(sqlite.prepare(`SELECT * FROM items WHERE sku = '${req.params.sku}'`).all());
});

class Repo {
  constructor() { this.pool = require("./pool"); }
  byTeam(req, res) {
    // ruleid: vygl.javascript.express.sql-injection-string-concat
    return this.pool.query("SELECT * FROM users WHERE team = '" + req.body.team + "'");
  }
}

app.get("/param", (req, res) => {
  // ok: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT * FROM users WHERE id = ?", [req.query.id], (err, rows) => res.json(rows));
});

app.get("/number", (req, res) => {
  // todook: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT * FROM users WHERE id = " + Number(req.query.id), (err, rows) => res.json(rows));
});

function mountRoutes(router, conn) {
  router.get("/injected", (req, res) => {
    // todoruleid: vygl.javascript.express.sql-injection-string-concat
    conn.query("SELECT * FROM logs WHERE level = '" + req.query.level + "'", (e, r) => res.json(r));
  });
}

app.get("/health", (req, res) => {
  // ok: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT 1", () => res.send("ok"));
});

module.exports = { app, Repo, mountRoutes };
