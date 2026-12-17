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
