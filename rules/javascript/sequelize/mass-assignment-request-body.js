const express = require("express");
const User = require("./models/user");
const app = express();

app.post("/register", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.mass-assignment-request-body
  const user = await User.create(req.body);
  res.json(user);
});

app.put("/profile/:id", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.mass-assignment-request-body
  await User.update(req.body, { where: { id: req.params.id } });
  res.sendStatus(204);
});

app.post("/register-safe", async (req, res) => {
  // ok: vygl.javascript.sequelize.mass-assignment-request-body
  const user = await User.create({ name: req.body.name, email: req.body.email });
  res.json(user);
});

// --- precision audit (ownership) ---
// From here on the file loads mongoose: `Model.create(req.body)` on a Mongoose
// model is reported by vygl.javascript.mongoose.mass-assignment-create, not here.
const mongoose = require("mongoose");
const Doc = mongoose.model("Doc", new mongoose.Schema({ title: String }));
app.post("/docs", async (req, res) => {
  // ok: vygl.javascript.sequelize.mass-assignment-request-body
  const doc = await Doc.create(req.body);
  res.json(doc);
});

// Same file (mongoose loaded): methods the mongoose rule does not report stay
// with this rule.
app.put("/rows", async (req, res) => {
  // ruleid: vygl.javascript.sequelize.mass-assignment-request-body
  await Row.bulkCreate(req.body);
  // ruleid: vygl.javascript.sequelize.mass-assignment-request-body
  await Row.upsert(req.body);
  res.end();
});
