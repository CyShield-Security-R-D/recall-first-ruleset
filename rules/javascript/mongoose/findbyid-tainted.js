const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const Doc = mongoose.model("Doc", new mongoose.Schema({ title: String }));

app.get("/doc/:id", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.findbyid-tainted
  const d = await Doc.findById(req.params.id);
  res.json(d);
});

app.post("/doc/lookup", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.findbyid-tainted
  const d = await Doc.findByIdAndDelete(req.body.id);
  res.json(d);
});

app.get("/doc-safe/:id", async (req, res) => {
  // ok: vygl.javascript.mongoose.findbyid-tainted
  const d = await Doc.findById(String(req.params.id));
  res.json(d);
});

app.get("/doc-cast/:id", async (req, res) => {
  // ok: vygl.javascript.mongoose.findbyid-tainted
  const d = await Doc.findById(new mongoose.Types.ObjectId(req.params.id));
  res.json(d);
});

const sanitize = require("mongo-sanitize");
app.get("/doc-clean/:id", async (req, res) => {
  // ok: vygl.javascript.mongoose.findbyid-tainted
  const d = await Doc.findById(sanitize(req.params.id));
  res.json(d);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { params: { id: "507f1f77bcf86cd799439011" } };
// ok: vygl.javascript.mongoose.findbyid-tainted
const bootstrap = Doc.findById(staticCfg.params.id);
