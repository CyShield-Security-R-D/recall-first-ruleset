const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const User = mongoose.model("User", new mongoose.Schema({ name: String, email: String, passwordHash: String }));

const ALLOWED_SORT = ["name", "email", "createdAt"];

app.get("/users", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.query-where-builder-injection
  const rows = await User.find().sort(req.query.sortBy);
  res.json(rows);
});

app.get("/users/proj", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.query-where-builder-injection
  const rows = await User.find().select(req.query.fields);
  res.json(rows);
});

app.get("/users-safe", async (req, res) => {
  const sortField = ALLOWED_SORT.includes(req.query.sortBy) ? "createdAt" : "name";
  // ok: vygl.javascript.mongoose.query-where-builder-injection
  const rows = await User.find().sort(sortField).select("name email");
  res.json(rows);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { sortBy: "name" } };
// ok: vygl.javascript.mongoose.query-where-builder-injection
const bootstrap = User.find().sort(staticCfg.query.sortBy);
