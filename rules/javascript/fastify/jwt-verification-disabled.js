const fastify = require("fastify")();
const jwt = require("jsonwebtoken");

// ruleid: vygl.javascript.fastify.jwt-verification-disabled
fastify.register(require("@fastify/jwt"), {
  secret: process.env.JWT_SECRET,
  verify: { algorithms: ["none"] },
});

// ruleid: vygl.javascript.fastify.jwt-verification-disabled
fastify.register(require("@fastify/jwt"), {
  secret: process.env.JWT_SECRET,
  verify: { ignoreExpiration: true },
});

fastify.get("/me", async (req, reply) => {
  const token = req.headers.authorization.slice(7);
  // ruleid: vygl.javascript.fastify.jwt-verification-disabled
  const claims = jwt.decode(token);
  return claims;
});

fastify.get("/claims", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.jwt-verification-disabled
  const claims = req.jwtDecode();
  return claims;
});

// ok: vygl.javascript.fastify.jwt-verification-disabled
fastify.register(require("@fastify/jwt"), {
  secret: process.env.JWT_SECRET,
  verify: { algorithms: ["HS256"] },
});

fastify.get("/secure", async (req, reply) => {
  // ok: vygl.javascript.fastify.jwt-verification-disabled
  const claims = await req.jwtVerify();
  return claims;
});

module.exports = fastify;
