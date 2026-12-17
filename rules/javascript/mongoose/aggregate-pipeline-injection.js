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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.mongoose.aggregate-pipeline-injection
    const out = await Sale.aggregate(record.body.pipeline);
  });
}

app.get("/agg-options", async (req, res) => {
  // request data only reaches the options argument, the pipeline is constant
  // ok: vygl.javascript.mongoose.aggregate-pipeline-injection
  const out = await Sale.aggregate([{ $match: { region: "us" } }], { allowDiskUse: req.query.disk });
  res.json(out);
});

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.mongoose.aggregate-pipeline-injection
  const out = await Sale.aggregate(event.body.pipeline);
  context.json(out);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.mongoose.aggregate-pipeline-injection
  const out = await Sale.aggregate(event.body.pipeline);
  context.json(out);
  });
}
