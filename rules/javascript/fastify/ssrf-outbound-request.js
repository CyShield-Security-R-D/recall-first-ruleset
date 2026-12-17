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

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.ssrf-outbound-request
    fetch(comment.body);
    return index;
  });
}

fastify.post("/notify", async (req, reply) => {
  // tainted BODY posted to a fixed URL is not SSRF
  // ok: vygl.javascript.fastify.ssrf-outbound-request
  await axios.post(HOOK_BASE + "/notify", { text: req.body.text });
  // ok: vygl.javascript.fastify.ssrf-outbound-request
  await fetch(HOOK_BASE + "/notify", { method: "POST", body: JSON.stringify(req.body) });
  return { ok: true };
});

// --- review pass 2: a hook registered inline is a request handler too, whatever its
// parameters are called; a two-parameter callback of an unrelated method is not ---
fastify.addHook('preHandler', async (q, r) => {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const r = await axios.get(q.query.url);
  return r.data;
});
items.forEach(async (q, r) => {
  // ok: vygl.javascript.fastify.ssrf-outbound-request
  const r = await axios.get(q.query.url);
  return r.data;
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.ssrf-outbound-request
    return axios.get(q.query.url);
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.ssrf-outbound-request
    return axios.get(job.query.url);
  },
};

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const r = await axios.get(payload.url);
  return r.data;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.fastify.ssrf-outbound-request
  const r = await axios.get(payload.url);
  return r.data;
});
