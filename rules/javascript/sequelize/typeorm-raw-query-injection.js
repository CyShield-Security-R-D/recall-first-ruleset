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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.sequelize.typeorm-raw-query-injection
    const rows = await manager.query("SELECT * FROM users WHERE id = " + record.query.id);
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const manager = getManager();
  // ruleid: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await manager.query(`SELECT * FROM users WHERE name = '${event.body.name}'`);
  context.json(rows);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  const manager = getManager();
  // ok: vygl.javascript.sequelize.typeorm-raw-query-injection
  const rows = await manager.query(`SELECT * FROM users WHERE name = '${event.body.name}'`);
  context.json(rows);
  });
}
