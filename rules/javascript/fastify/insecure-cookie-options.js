const fastify = require("fastify")();

fastify.post("/login", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.insecure-cookie-options
  reply.setCookie("session", "abc123", { httpOnly: false, path: "/" });
  return { ok: true };
});

fastify.post("/login2", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.insecure-cookie-options
  reply.setCookie("token", "xyz", { secure: false, httpOnly: true });
  return { ok: true };
});

// ruleid: vygl.javascript.fastify.insecure-cookie-options
fastify.register(require("@fastify/session"), {
  secret: process.env.SESSION_SECRET,
  cookie: { secure: false },
});

fastify.post("/login-safe", async (req, reply) => {
  // ok: vygl.javascript.fastify.insecure-cookie-options
  reply.setCookie("session", "abc123", { httpOnly: true, secure: true, sameSite: "lax" });
  return { ok: true };
});

module.exports = fastify;
