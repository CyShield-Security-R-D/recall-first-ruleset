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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.mongoose.regex-query-injection
    const rows = await Article.find({ title: { $regex: record.query.q, $options: "i" } });
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const q = event.body.q; // body parsed by a middleware (middy http-json-body-parser)
  // ruleid: vygl.javascript.mongoose.regex-query-injection
  const rows = await Article.find({ title: { $regex: q, $options: "i" } });
  return { statusCode: 200, body: JSON.stringify(rows) };
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
    // ok: vygl.javascript.mongoose.regex-query-injection
    const rows = await Article.find({ title: { $regex: event.body.q, $options: "i" } });
  });
}
