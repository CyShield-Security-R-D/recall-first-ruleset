const fastify = require("fastify")();
const jwt = require("@fastify/jwt");

// ruleid: vygl.javascript.fastify.hardcoded-secret
fastify.register(jwt, { secret: "super-secret-key-123" });

// ruleid: vygl.javascript.fastify.hardcoded-secret
fastify.register(require("@fastify/cookie"), { secret: "my-cookie-signing-secret" });

// ruleid: vygl.javascript.fastify.hardcoded-secret
fastify.register(require("@fastify/session"), { secret: "another-hardcoded-session-secret-value" });

// ok: vygl.javascript.fastify.hardcoded-secret
fastify.register(jwt, { secret: process.env.JWT_SECRET });

// ok: vygl.javascript.fastify.hardcoded-secret
fastify.register(require("@fastify/cookie"), { secret: process.env.COOKIE_SECRET });

module.exports = fastify;
