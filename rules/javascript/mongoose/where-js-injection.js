const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const Product = mongoose.model("Product", new mongoose.Schema({ name: String, qty: Number }));

app.get("/expensive", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.where-js-injection
  const rows = await Product.find({ $where: "this.qty > " + req.query.min });
  res.json(rows);
});

app.get("/match", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.where-js-injection
  const rows = await Product.find().$where(`this.name == '${req.query.name}'`);
  res.json(rows);
});

app.post("/filter", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.where-js-injection
  const rows = await Product.findOne({ active: true, $where: req.body.expr });
  res.json(rows);
});

app.get("/expensive-safe", async (req, res) => {
  // ok: vygl.javascript.mongoose.where-js-injection
  const rows = await Product.find({ qty: { $gt: Number(req.query.min) } });
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { min: "10" } };
// ok: vygl.javascript.mongoose.where-js-injection
const bootstrap = Product.find({ $where: "this.qty > " + staticCfg.query.min });

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.mongoose.where-js-injection
    const rows = await Product.find({ $where: "this.qty > " + record.query.min });
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.mongoose.where-js-injection
  const rows = await Product.findOne({ active: true, $where: event.body.expr });
  context.json(rows);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.mongoose.where-js-injection
  const rows = await Product.findOne({ active: true, $where: event.body.expr });
  context.json(rows);
  });
}
