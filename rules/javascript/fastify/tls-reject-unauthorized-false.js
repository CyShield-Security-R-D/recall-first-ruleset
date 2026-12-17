const fastify = require("fastify")();
const https = require("https");
const axios = require("axios");

fastify.get("/call", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.tls-reject-unauthorized-false
  const agent = new https.Agent({ rejectUnauthorized: false });
  const r = await axios.get("https://internal.svc/api", { httpsAgent: agent });
  return r.data;
});

// ruleid: vygl.javascript.fastify.tls-reject-unauthorized-false
const insecure = { rejectUnauthorized: false, keepAlive: true };

fastify.get("/safe-call", async (req, reply) => {
  // ok: vygl.javascript.fastify.tls-reject-unauthorized-false
  const agent = new https.Agent({ ca: process.env.INTERNAL_CA });
  const r = await axios.get("https://internal.svc/api", { httpsAgent: agent });
  return r.data;
});

module.exports = { fastify, insecure };
