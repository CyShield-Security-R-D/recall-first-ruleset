const fastify = require("fastify")();
const User = require("./models/user");
const prisma = require("./prisma");

fastify.post("/users", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.mass-assignment
  const user = await User.create(req.body);
  return user;
});

fastify.post("/users-orm", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.mass-assignment
  const u = new User(req.body);
  return u;
});

fastify.post("/users-prisma", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.mass-assignment
  return prisma.user.create({ data: req.body });
});

const _ = require("lodash");
const lodash = require("lodash");

fastify.post("/users-safe", async (req, reply) => {
  // ok: vygl.javascript.fastify.mass-assignment
  const user = await User.create(_.pick(req.body, ["email", "name"]));
  return user;
});

fastify.post("/users-safe-lodash", async (req, reply) => {
  // ok: vygl.javascript.fastify.mass-assignment
  const user = await User.create(lodash.pick(req.body, ["email", "name"]));
  return user;
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.mass-assignment
User.create(cfg.body);

module.exports = fastify;
