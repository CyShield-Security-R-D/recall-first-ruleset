const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const User = mongoose.model("User", new mongoose.Schema({ name: String, pass: String }));

app.post("/login", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.query-operator-injection
  const user = await User.findOne({ name: req.body.name, pass: req.body.pass });
  res.json(user);
});

app.get("/search", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.query-operator-injection
  const rows = await User.find(req.query);
  res.json(rows);
});

app.delete("/user", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.query-operator-injection
  await User.deleteMany({ name: req.body.name });
  res.sendStatus(204);
});

app.post("/login-safe", async (req, res) => {
  // ok: vygl.javascript.mongoose.query-operator-injection
  const user = await User.findOne({ name: String(req.body.name), pass: String(req.body.pass) });
  res.json(user);
});

app.get("/list", async (req, res) => {
  // ok: vygl.javascript.mongoose.query-operator-injection
  const rows = await User.find({ active: true });
  res.json(rows);
});

// A strapi-style service method (NOT an HTTP route handler): the query filter is
// built from a plain function parameter, not a request — must not fire.
async function findByEmail(email) {
  // ok: vygl.javascript.mongoose.query-operator-injection
  return User.findOne({ email });
}

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.mongoose.query-operator-injection
    const user = await User.findOne({ name: record.body.name, pass: record.body.pass });
  });
}

// --- precision audit: only the query document is the operator-injection sink ---
app.get("/audit-cb", async (req, res) => {
  const wanted = req.query.ids;
  // Array.prototype.find with a callback is not a Mongo query
  // ok: vygl.javascript.mongoose.query-operator-injection
  const hit = wanted.find((id) => id.length > 3);
  // request data only reaches the trailing options argument
  // ok: vygl.javascript.mongoose.query-operator-injection
  const rows = await User.find({ active: true }, null, { limit: Number.parseInt(req.query.limit, 10) || req.query.fallback });
  res.json({ hit, rows });
});

app.post("/audit-second-arg", async (req, res) => {
  // the update document is client-chosen: operators and fields are injected
  // ruleid: vygl.javascript.mongoose.query-operator-injection
  await User.updateOne({ _id: res.locals.userId }, { $set: req.body });
  // the projection is client-chosen: hidden fields can be selected
  // ruleid: vygl.javascript.mongoose.query-operator-injection
  const rows = await User.find({ active: true }, req.query.fields);
  // literal filter and update, request data only in the options
  // ok: vygl.javascript.mongoose.query-operator-injection
  await User.updateMany({ stale: true }, { $set: { archived: true } }, { maxTimeMS: req.query.t });
  res.json(rows);
});

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.mongoose.query-operator-injection
  const user = await User.findOne({ name: event.body.name, pass: event.body.pass });
  context.json(user);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.mongoose.query-operator-injection
  const user = await User.findOne({ name: event.body.name, pass: event.body.pass });
  context.json(user);
  });
}
