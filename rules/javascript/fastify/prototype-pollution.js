const fastify = require("fastify")();
const _ = require("lodash");

const config = { theme: "light" };

fastify.post("/settings", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.prototype-pollution
  _.merge(config, req.body);
  return config;
});

fastify.post("/settings2", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.prototype-pollution
  _.defaultsDeep(config, req.body);
  return config;
});

fastify.post("/patch", async (req, reply) => {
  const target = {};
  // ruleid: vygl.javascript.fastify.prototype-pollution
  Object.assign(target, req.body);
  return target;
});

fastify.post("/safe-pick", async (req, reply) => {
  // ok: vygl.javascript.fastify.prototype-pollution
  const next = { theme: req.body.theme, lang: req.body.lang };
  return next;
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.prototype-pollution
_.merge(config, cfg.body);

module.exports = fastify;
