const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const User = mongoose.model("User", new mongoose.Schema({ name: String, email: String, role: String }));

app.post("/register", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.mass-assignment-create
  const u = await User.create(req.body);
  res.json(u);
});

app.post("/register2", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.mass-assignment-create
  const u = new User(req.body);
  await u.save();
  res.json(u);
});

app.post("/bulk", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.mass-assignment-create
  await User.insertMany(req.body);
  res.sendStatus(201);
});

app.post("/register-safe", async (req, res) => {
  // ok: vygl.javascript.mongoose.mass-assignment-create
  const u = await User.create({ name: String(req.body.name), email: String(req.body.email), role: "user" });
  res.json(u);
});
