const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const Event = mongoose.model("Event", new mongoose.Schema({ type: String, userId: String }));

app.post("/types", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.distinct-field-injection
  const vals = await Event.distinct("type", req.body.filter);
  res.json(vals);
});

app.get("/count", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.distinct-field-injection
  const n = await Event.count(req.query);
  res.json({ n });
});

app.get("/types-safe", async (req, res) => {
  // ok: vygl.javascript.mongoose.distinct-field-injection
  const vals = await Event.distinct("type", { userId: String(req.query.userId) });
  res.json(vals);
});

const sanitize = require("mongo-sanitize");
app.post("/types-clean", async (req, res) => {
  // ok: vygl.javascript.mongoose.distinct-field-injection
  const vals = await Event.distinct("type", sanitize(req.body.filter));
  res.json(vals);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { filter: { userId: "u1" } } };
// ok: vygl.javascript.mongoose.distinct-field-injection
const bootstrap = Event.distinct("type", staticCfg.body.filter);

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.mongoose.distinct-field-injection
    const vals = await Event.distinct("type", record.body.filter);
  });
}

// --- precision audit ---
app.get("/audit-count-cb", async (req, res) => {
  const min = req.query.min;
  // a predicate callback is a collection helper, not a Mongo filter document
  // ok: vygl.javascript.mongoose.distinct-field-injection
  const n = cachedRows.count((row) => row.n > min);
  res.json(n);
});

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.mongoose.distinct-field-injection
  const vals = await Event.distinct("type", event.body.filter);
  context.json(vals);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.mongoose.distinct-field-injection
  const vals = await Event.distinct("type", event.body.filter);
  context.json(vals);
  });
}
