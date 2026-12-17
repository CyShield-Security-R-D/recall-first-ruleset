// --- precision audit (framework gate) ---
// This block sits BEFORE the framework is required: CommonJS code that does not
// use fastify. The old gate alternative `require ...` matched any CommonJS file.
const gateProbeHost = require("./container");
gateProbeHost.register(function (scope, opts) {
  // ok: vygl.javascript.fastify.route-missing-schema-validation
  scope.post("/probe", async function (a, b) { return {}; });
});
// --- end precision audit (framework gate) ---

const fastify = require("fastify")();

// ruleid: vygl.javascript.fastify.route-missing-schema-validation
fastify.post("/users", async (req, reply) => {
  const u = req.body;
  return { created: u.email };
});

// ruleid: vygl.javascript.fastify.route-missing-schema-validation
fastify.put("/users/:id", async function (req, reply) {
  return { updated: req.params.id };
});

const userSchema = {
  body: {
    type: "object",
    required: ["email"],
    properties: { email: { type: "string", format: "email" } },
  },
};

// ok: vygl.javascript.fastify.route-missing-schema-validation
fastify.post("/users2", { schema: userSchema }, async (req, reply) => {
  return { created: req.body.email };
});

// ok: vygl.javascript.fastify.route-missing-schema-validation
fastify.get("/users", async (req, reply) => {
  return [];
});

module.exports = fastify;
