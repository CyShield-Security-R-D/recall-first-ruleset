const fastify = require("fastify")();
const axios = require("axios");
const undici = require("undici");
const got = require("got");
const superagent = require("superagent");
const http = require("http");
const https = require("https");

fastify.get("/fetch", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const r = await axios.get(req.query.url);
  return r.data;
});

fastify.post("/proxy", async (req, reply) => {
  const target = req.body.target;
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const { body } = await undici.request(target);
  return body;
});

fastify.get("/preview", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const res = await fetch(req.query.link);
  return res.text();
});

fastify.get("/gotfetch", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const r = await got.get(req.params.url);
  return r.body;
});

fastify.get("/sagent", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const r = await superagent.post(req.headers["x-webhook-url"]);
  return r.body;
});

fastify.get("/httpreq", async (req, reply) => {
  const endpoint = req.query.endpoint;
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  https.request(endpoint, (r) => r.pipe(reply.raw)).end();
});

fastify.post("/undici-stream", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  await undici.stream(req.body.url, { method: "GET" }, () => reply.raw);
});

const ALLOWED_HOSTS = new Set(["api.partner.com"]);
fastify.get("/safe-fetch", async (req, reply) => {
  const u = new URL(req.query.url);
  if (!ALLOWED_HOSTS.has(u.hostname)) throw new Error("blocked");
  // ok: vygl.javascript.fastify.ssrf-outbound-request
  const r = await axios.get("https://api.partner.com/status");
  return r.data;
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.ssrf-outbound-request
axios.get(cfg.query.url);

module.exports = fastify;
