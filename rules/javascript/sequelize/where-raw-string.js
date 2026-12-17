const express = require("express");
const { Op } = require("sequelize");
const User = require("./models/user");
const app = express();

app.get("/filter", async (req, res) => {
  const users = await User.findAll({
    // ruleid: vygl.javascript.sequelize.where-raw-string
    where: { [Op.and]: "name = '" + req.query.name + "'" },
  });
  res.json(users);
});

app.get("/filter-or", async (req, res) => {
  const users = await User.findAll({
    // ruleid: vygl.javascript.sequelize.where-raw-string
    where: { [Op.or]: `email = '${req.body.email}'` },
  });
  res.json(users);
});

app.get("/safe-filter", async (req, res) => {
  const users = await User.findAll({
    // ok: vygl.javascript.sequelize.where-raw-string
    where: { name: { [Op.eq]: req.query.name } },
  });
  res.json(users);
});
