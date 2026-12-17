const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const Tx = mongoose.model("Tx", new mongoose.Schema({ amount: Number }));

app.post("/compute", async (req, res) => {
  const out = await Tx.aggregate([
    {
      $addFields: {
        // ruleid: vygl.javascript.mongoose.aggregation-function-operator
        score: { $function: { body: "function(a){ return " + req.body.expr + "; }", args: ["$amount"], lang: "js" } },
      },
    },
  ]);
  res.json(out);
});

app.post("/acc", async (req, res) => {
  const out = await Tx.aggregate([
    {
      $group: {
        _id: null,
        // ruleid: vygl.javascript.mongoose.aggregation-function-operator
        total: { $accumulator: { init: "function(){ return 0; }", accumulate: req.body.acc, accumulateArgs: ["$amount"], merge: "function(a,b){return a+b;}", lang: "js" } },
      },
    },
  ]);
  res.json(out);
});

app.get("/compute-safe", async (req, res) => {
  const out = await Tx.aggregate([
    // ok: vygl.javascript.mongoose.aggregation-function-operator
    { $group: { _id: null, total: { $sum: "$amount" } } },
  ]);
  res.json(out);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { expr: "1+1" } };
// ok: vygl.javascript.mongoose.aggregation-function-operator
const bootstrap = Tx.aggregate([
  { $addFields: { score: { $function: { body: "function(){ return " + staticCfg.body.expr + "; }", args: [], lang: "js" } } } },
]);

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    await Tx.aggregate([
      // ok: vygl.javascript.mongoose.aggregation-function-operator
      { $addFields: { score: { $function: { body: record.body.expr, args: [], lang: "js" } } } },
    ]);
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const out = await Tx.aggregate([
    {
      $addFields: {
        // ruleid: vygl.javascript.mongoose.aggregation-function-operator
        score: { $function: { body: "function(a){ return " + event.body.expr + "; }", args: ["$amount"], lang: "js" } },
      },
    },
  ]);
  context.json(out);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  const out = await Tx.aggregate([
    {
      $addFields: {
        // ok: vygl.javascript.mongoose.aggregation-function-operator
        score: { $function: { body: "function(a){ return " + event.body.expr + "; }", args: ["$amount"], lang: "js" } },
      },
    },
  ]);
  context.json(out);
  });
}
