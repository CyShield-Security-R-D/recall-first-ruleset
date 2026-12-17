const fastify = require("fastify")();
const serialize = require("node-serialize");
const yaml = require("js-yaml");

fastify.post("/restore", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.unsafe-deserialization
  const obj = serialize.unserialize(req.body.state);
  return obj;
});

fastify.post("/config", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.unsafe-deserialization
  const cfg = yaml.load(req.body.yaml);
  return cfg;
});

fastify.post("/safe-config", async (req, reply) => {
  // ok: vygl.javascript.fastify.unsafe-deserialization
  const cfg = JSON.parse(req.body.json);
  return cfg;
});

fastify.post("/safe-yaml", async (req, reply) => {
  const literal = "name: app\nport: 8080";
  // ok: vygl.javascript.fastify.unsafe-deserialization
  return yaml.load(literal);
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.unsafe-deserialization
serialize.unserialize(cfg.body.state);

module.exports = fastify;
