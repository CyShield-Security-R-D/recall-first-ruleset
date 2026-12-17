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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.mongoose.query-where-builder-injection
    const rows = await User.find().sort(record.query.sortBy);
  });
}

// --- precision audit ---
app.get("/audit-sort-cb", async (req, res) => {
  const order = req.query.order;
  // a comparator callback is Array.prototype.sort, not a Mongo sort spec
  // ok: vygl.javascript.mongoose.query-where-builder-injection
  const sorted = rowsCache.sort((a, b) => (order === "desc" ? b.n - a.n : a.n - b.n));
  res.json(sorted);
});

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const sortBy = event.body.sortBy; // body parsed by a middleware (middy http-json-body-parser)
  // ruleid: vygl.javascript.mongoose.query-where-builder-injection
  const rows = await User.find().sort(sortBy);
  return { statusCode: 200, body: JSON.stringify(rows) };
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
    // ok: vygl.javascript.mongoose.query-where-builder-injection
    const rows = await User.find().sort(event.body.sortBy);
  });
}
