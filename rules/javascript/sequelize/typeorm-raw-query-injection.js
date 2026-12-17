const express = require("express");
const { getManager } = require("typeorm");
const app = express();

app.get("/users", async (req, res) => {
  const manager = getManager();
  // ruleid: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await manager.query("SELECT * FROM users WHERE id = " + req.query.id);
  res.json(rows);
});

app.post("/search", async (req, res) => {
  const manager = getManager();
  // ruleid: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await manager.query(`SELECT * FROM users WHERE name = '${req.body.name}'`);
  res.json(rows);
});

app.get("/connection", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await connection.query("SELECT * FROM users WHERE id = " + req.query.id);
  res.json(rows);
});

app.get("/datasource", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await dataSource.query("SELECT * FROM users WHERE id = " + req.params.id);
  res.json(rows);
});

app.get("/queryrunner", async (req, res) => {
  const queryRunner = dataSource.createQueryRunner();
  // ruleid: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await queryRunner.query("SELECT * FROM users WHERE name = '" + req.body.name + "'");
  res.json(rows);
});

app.get("/repository", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await repository.query("SELECT * FROM users WHERE id = " + req.query.id);
  res.json(rows);
});

app.get("/safe", async (req, res) => {
  const manager = getManager();
  // ok: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await manager.query("SELECT * FROM users WHERE id = $1", [req.query.id]);
  res.json(rows);
});

app.get("/safe-num", async (req, res) => {
  const manager = getManager();
  // ok: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await manager.query("SELECT * FROM users WHERE id = " + Number(req.query.id));
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.sequelize.typeorm-raw-query-injection
const bootstrap = connection.query("SELECT * FROM users WHERE id = " + staticCfg.query.id);
