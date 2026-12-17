const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const Article = mongoose.model("Article", new mongoose.Schema({ title: String }));

app.get("/search", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.regex-query-injection
  const rows = await Article.find({ title: { $regex: req.query.q, $options: "i" } });
  res.json(rows);
});

app.get("/search2", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.regex-query-injection
  const rows = await Article.find({ title: new RegExp(req.query.q, "i") });
  res.json(rows);
});

app.get("/search-safe", async (req, res) => {
  // ok: vygl.javascript.mongoose.regex-query-injection
  const rows = await Article.find({ title: { $regex: "^draft-", $options: "i" } });
  res.json(rows);
});

app.get("/exact", async (req, res) => {
  // ok: vygl.javascript.mongoose.regex-query-injection
  const rows = await Article.find({ title: String(req.query.q) });
  res.json(rows);
});

const _ = require("lodash");
app.get("/search-escaped", async (req, res) => {
  // ok: vygl.javascript.mongoose.regex-query-injection
  const rows = await Article.find({ title: { $regex: _.escapeRegExp(req.query.q), $options: "i" } });
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { q: "^draft-" } };
// ok: vygl.javascript.mongoose.regex-query-injection
const bootstrap = Article.find({ title: { $regex: staticCfg.query.q, $options: "i" } });
