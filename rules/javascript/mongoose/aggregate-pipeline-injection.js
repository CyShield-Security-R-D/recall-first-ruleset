const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const Sale = mongoose.model("Sale", new mongoose.Schema({ region: String, amount: Number }));

app.post("/agg", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.aggregate-pipeline-injection
  const out = await Sale.aggregate(req.body.pipeline);
  res.json(out);
});

app.post("/agg-match", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.aggregate-pipeline-injection
  const out = await Sale.aggregate([{ $match: req.body.match }]);
  res.json(out);
});

app.post("/agg-append", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.aggregate-pipeline-injection
  const out = await Sale.aggregate().append(req.body.stage);
  res.json(out);
});

app.get("/agg-safe", async (req, res) => {
  // ok: vygl.javascript.mongoose.aggregate-pipeline-injection
  const out = await Sale.aggregate([
    { $match: { region: String(req.query.region) } },
    { $group: { _id: "$region", total: { $sum: "$amount" } } },
  ]);
  res.json(out);
});

const sanitize = require("mongo-sanitize");
app.post("/agg-clean", async (req, res) => {
  // ok: vygl.javascript.mongoose.aggregate-pipeline-injection
  const out = await Sale.aggregate(sanitize(req.body.pipeline));
  res.json(out);
});

// A config object that merely has request-shaped keys, used at module top level
// (no request handler around it) — must NOT be treated as a taint source.
const staticCfg = { body: { pipeline: [{ $match: { region: "us" } }] } };
// ok: vygl.javascript.mongoose.aggregate-pipeline-injection
const bootstrap = Sale.aggregate(staticCfg.body.pipeline);
