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
