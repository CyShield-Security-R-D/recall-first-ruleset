const fastify = require("fastify")();
const cors = require("@fastify/cors");

// ruleid: vygl.javascript.fastify.cors-reflect-any-origin
fastify.register(cors, { origin: true });

// ruleid: vygl.javascript.fastify.cors-reflect-any-origin
fastify.register(require("@fastify/cors"), { origin: "*", credentials: true });

const app = require("fastify")();
// ok: vygl.javascript.fastify.cors-reflect-any-origin
app.register(cors, { origin: ["https://app.example.com", "https://admin.example.com"] });

// ok: vygl.javascript.fastify.cors-reflect-any-origin
app.register(cors, {
  origin: (origin, cb) => {
    cb(null, origin === "https://app.example.com");
  },
});

// Mitigation named by the message: restrict origin to an explicit allowlist of
// trusted domains, or to a function that validates the origin.
const ALLOWED_ORIGINS = ["https://app.example.com", "https://admin.example.com"];

const credApp = require("fastify")();
// ok: vygl.javascript.fastify.cors-reflect-any-origin
credApp.register(cors, { origin: ALLOWED_ORIGINS, credentials: true });

// ok: vygl.javascript.fastify.cors-reflect-any-origin
credApp.register(cors, {
  origin: (origin, cb) => {
    if (ALLOWED_ORIGINS.includes(origin)) return cb(null, true);
    cb(new Error("origin not allowed"), false);
  },
  credentials: true,
});

module.exports = fastify;
