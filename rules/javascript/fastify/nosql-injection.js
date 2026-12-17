const fastify = require("fastify")();
const User = require("./models/user");

fastify.post("/login", async (req, reply) => {
  const users = req.mongo.db.collection("users");
  // ruleid: vygl.javascript.fastify.nosql-injection
  const user = await users.findOne({ username: req.body.username, password: req.body.password });
  return user;
});

fastify.get("/search", async (req, reply) => {
  const col = req.mongo.db.collection("posts");
  // ruleid: vygl.javascript.fastify.nosql-injection
  return col.find({ author: req.query.author }).toArray();
});

fastify.post("/find", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.nosql-injection
  return User.findOne({ email: req.body.email });
});

fastify.get("/safe/:id", async (req, reply) => {
  const id = String(req.params.id);
  // ok: vygl.javascript.fastify.nosql-injection
  return User.findOne({ _id: id });
});

// Standalone service method (Strapi-style), not a Fastify route handler.
// The email param is a plain function argument, not Fastify request data.
const resetPasswordByEmail = async (email, password) => {
  // ok: vygl.javascript.fastify.nosql-injection
  const user = await strapi.db.query("admin::user").findOne({ where: { email } });
  return user;
};

const exists = async (attributes = {}) => {
  // ok: vygl.javascript.fastify.nosql-injection
  return (await strapi.db.query("admin::user").count({ where: attributes })) > 0;
};

module.exports = fastify;
