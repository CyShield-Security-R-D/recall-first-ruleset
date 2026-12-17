const express = require('express');
const mysql = require('mysql2');
const app = express();

// MUST FIRE: client from a constructor (the shape the swarm already binds)
const pool = mysql.createPool({});
app.get('/a', (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  pool.query("SELECT * FROM u WHERE id = " + req.query.id, cb);
});

// MUST FIRE: db handle imported from another module
const db = require('./db');
app.get('/b', (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  db.query("SELECT * FROM u WHERE id = " + req.query.id, cb);
});

// MUST FIRE: template literal on an imported handle
app.get('/c', (req, res) => {
  // ruleid: vygl.javascript.express.sql-injection-string-concat
  db.execute(`SELECT * FROM u WHERE id = ${req.query.id}`, cb);
});

// MUST FIRE: connection held on `this`. (Until 2026-09-23 this method took only
// `req`; the rule's sources need a (req, res) handler shape, so the line never fired
// at any version and did not test the `this.db` binding. One-parameter methods are a
// documented false negative in the rule's spec.)
class Repo {
  constructor(conn) { this.db = conn; }
  find(req, res) {
    // ruleid: vygl.javascript.express.sql-injection-string-concat
    return this.db.query("SELECT * FROM u WHERE n = " + req.query.n);
  }
}

// MUST NOT FIRE: not a database handle
app.get('/d', (req, res) => {
  const cache = new Map();
  // ok: vygl.javascript.express.sql-injection-string-concat
  cache.get("k" + req.query.id);
});
function cb() {}
module.exports = { app, Repo };
