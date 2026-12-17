const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const Order = mongoose.model("Order", new mongoose.Schema({ sku: String, total: Number }));

app.post("/report", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.mapreduce-user-code
  const out = await Order.mapReduce({
    map: "function() { emit(this.sku, " + req.body.field + "); }",
    reduce: function (k, v) { return Array.sum(v); },
  });
  res.json(out);
});

app.post("/report-reduce", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.mapreduce-user-code
  const out = await Order.mapReduce({
    map: function () { emit(this.sku, this.total); },
    reduce: new Function("k", "vals", req.body.reducer),
  });
  res.json(out);
});

app.get("/report-safe", async (req, res) => {
  // ok: vygl.javascript.mongoose.mapreduce-user-code
  const out = await Order.aggregate([
    { $match: { sku: String(req.query.sku) } },
    { $group: { _id: "$sku", total: { $sum: "$total" } } },
  ]);
  res.json(out);
});
