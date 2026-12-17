// Semantic tests for vygl.javascript.sequelize.raw-query-string-injection (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
const { Sequelize, QueryTypes } = require("sequelize");
const express = require("express");

const app = express();
const sequelize = new Sequelize("sqlite::memory:");
const BY_NAME = "SELECT * FROM users WHERE name = :name";

app.get("/users", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.raw-query-string-injection
  res.json(await sequelize.query("SELECT * FROM users WHERE name = '" + req.query.name + "'"));
});

app.post("/search", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.raw-query-string-injection
  res.json(await sequelize.query(`SELECT * FROM items WHERE title LIKE '%${req.body.q}%'`, { type: QueryTypes.SELECT }));
});

app.get("/replacements", async (req, res) => {
  // ok: vygl.javascript.sequelize.raw-query-string-injection
  res.json(await sequelize.query("SELECT * FROM users WHERE name = :name", { replacements: { name: req.query.name } }));
});

app.get("/constant", async (req, res) => {
  // ok: vygl.javascript.sequelize.raw-query-string-injection
  res.json(await sequelize.query(BY_NAME, { replacements: { name: req.query.name } }));
});

app.get("/number", async (req, res) => {
  // ok: vygl.javascript.sequelize.raw-query-string-injection
  res.json(await sequelize.query("SELECT * FROM users WHERE id = " + parseInt(req.query.id, 10)));
});

app.get("/literal", async (req, res) => {
  const { Op } = require("sequelize");
  // todoruleid: vygl.javascript.sequelize.raw-query-string-injection
  res.json(await sequelize.models.User.findAll({ where: sequelize.literal("name = '" + req.query.name + "'") }));
});
