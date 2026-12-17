const express = require("express");
const User = require("./models/user");
const app = express();

const ALLOWED = { name: "name", created: "created_at" };

app.get("/users", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.order-by-injection
  const users = await User.findAll({ order: req.query.sort });
  res.json(users);
});

app.get("/grouped", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.order-by-injection
  const users = await User.findAll({ group: req.query.by });
  res.json(users);
});

app.get("/safe", async (req, res) => {
  const column = ALLOWED[req.query.sort] || "created_at";
  // ok: vygl.javascript.sequelize.order-by-injection
  const users = await User.findAll({ order: [[column, "ASC"]] });
  res.json(users);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { sort: "name" } };
// ok: vygl.javascript.sequelize.order-by-injection
const bootstrap = User.findAll({ order: staticCfg.query.sort });
