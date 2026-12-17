const fastify = require("fastify")();

fastify.get("/go", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.open-redirect
  reply.redirect(req.query.next);
});

fastify.post("/login", async (req, reply) => {
  const dest = req.body.returnTo;
  // ruleid: vygl.javascript.fastify.open-redirect
  reply.redirect(302, dest);
});

fastify.get("/out", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.open-redirect
  reply.header("location", req.query.url).code(302).send();
});

fastify.get("/home", async (req, reply) => {
  // ok: vygl.javascript.fastify.open-redirect
  reply.redirect("/dashboard");
});

fastify.get("/safe-go", async (req, reply) => {
  // ok: vygl.javascript.fastify.open-redirect
  reply.redirect("/dashboard");
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
const resp = getReply();
// ok: vygl.javascript.fastify.open-redirect
resp.redirect(cfg.query.next);

module.exports = fastify;
