const express = require("express");
const { getRepository } = require("typeorm");
const { User } = require("./entity/User");
const app = express();

app.get("/users", async (req, res) => {
  const users = await getRepository(User)
    .createQueryBuilder("user")
    // ruleid: vygl.javascript.sequelize.typeorm-querybuilder-where-injection
    .where("user.id = " + req.query.id)
    .getMany();
  res.json(users);
});

app.post("/by-name", async (req, res) => {
  const users = await getRepository(User)
    .createQueryBuilder("user")
    // ruleid: vygl.javascript.sequelize.typeorm-querybuilder-where-injection
    .andWhere(`user.name = '${req.body.name}'`)
    .getMany();
  res.json(users);
});

app.get("/orwhere", async (req, res) => {
  const users = await getRepository(User)
    .createQueryBuilder("user")
    // ruleid: vygl.javascript.sequelize.typeorm-querybuilder-where-injection
    .orWhere("user.email = '" + req.query.email + "'")
    .getMany();
  res.json(users);
});

app.get("/having", async (req, res) => {
  const users = await getRepository(User)
    .createQueryBuilder("user")
    // ruleid: vygl.javascript.sequelize.typeorm-querybuilder-where-injection
    .having("COUNT(*) > " + req.query.min)
    .getMany();
  res.json(users);
});

app.get("/orderby", async (req, res) => {
  const users = await getRepository(User)
    .createQueryBuilder("user")
    // ruleid: vygl.javascript.sequelize.typeorm-querybuilder-where-injection
    .orderBy(req.query.sort)
    .getMany();
  res.json(users);
});

app.get("/safe", async (req, res) => {
  // ok: vygl.javascript.sequelize.typeorm-querybuilder-where-injection
  const users = await getRepository(User)
    .createQueryBuilder("user")
    .where("user.id = :id", { id: req.query.id })
    .getMany();
  res.json(users);
});

app.get("/safe-num", async (req, res) => {
  const users = await getRepository(User)
    .createQueryBuilder("user")
    // ok: vygl.javascript.sequelize.typeorm-querybuilder-where-injection
    .where("user.id = " + Number(req.query.id))
    .getMany();
  res.json(users);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { query: { id: "1" } };
// ok: vygl.javascript.sequelize.typeorm-querybuilder-where-injection
const bootstrap = getRepository(User)
  .createQueryBuilder("user")
  .where("user.id = " + staticCfg.query.id)
  .getMany();
