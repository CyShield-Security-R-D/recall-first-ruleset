const express = require("express");
const mongoose = require("mongoose");
const app = express();
app.use(express.json());

const User = mongoose.model("User", new mongoose.Schema({ name: String, email: String, isAdmin: Boolean }));

app.put("/profile/:id", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.update-operator-injection
  await User.findByIdAndUpdate(req.params.id, req.body);
  res.sendStatus(200);
});

app.patch("/profile/:id", async (req, res) => {
  // ruleid: vygl.javascript.mongoose.update-operator-injection
  await User.updateOne({ _id: req.params.id }, req.body.update);
  res.sendStatus(200);
});

app.put("/profile-safe/:id", async (req, res) => {
  // ok: vygl.javascript.mongoose.update-operator-injection
  await User.findByIdAndUpdate(req.params.id, {
    $set: { name: String(req.body.name), email: String(req.body.email) },
  });
  res.sendStatus(200);
});
