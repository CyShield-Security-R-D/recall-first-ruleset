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
