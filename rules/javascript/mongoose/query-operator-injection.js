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
