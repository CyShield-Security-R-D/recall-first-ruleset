const express = require("express");
const { Sequelize } = require("sequelize");
const User = require("./models/user");
const app = express();

app.get("/sorted", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ order: Sequelize.literal(req.query.sort) });
  res.json(users);
});

app.get("/computed", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  const cond = Sequelize.literal("score > " + req.query.min);
  const users = await User.findAll({ where: cond });
  res.json(users);
});

app.get("/col", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  const c = Sequelize.col(req.query.column);
  res.json(c);
});

app.get("/fn", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.literal-injection
  const c = Sequelize.fn("MAX", req.query.column);
  res.json(c);
});

app.get("/safe-literal", async (req, res) => {
  // ok: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ order: Sequelize.literal("created_at DESC") });
  res.json(users);
});

app.get("/safe-where", async (req, res) => {
  // ok: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ where: { score: req.query.min } });
  res.json(users);
});

app.get("/safe-num", async (req, res) => {
  // ok: vygl.javascript.sequelize.literal-injection
  const users = await User.findAll({ order: Sequelize.literal("score > " + Number(req.query.min)) });
  res.json(users);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { sort: "created_at DESC" } };
// ok: vygl.javascript.sequelize.literal-injection
const bootstrap = User.findAll({ order: Sequelize.literal(staticCfg.query.sort) });
