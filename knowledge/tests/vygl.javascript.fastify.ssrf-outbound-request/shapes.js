// Semantic tests for vygl.javascript.fastify.ssrf-outbound-request (spec revision 1).
// ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
// todoruleid: documented false negative; todook: documented false positive.
const fastify = require("fastify")();
const axios = require("axios");

const ALLOWED = new Set(["news.example.org"]);

fastify.get("/fetch", async (request, reply) => {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const r = await axios.get(request.query.url);
  return r.data;
});

fastify.post("/hook", async (request, reply) => {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request
  const r = await fetch(`http://${request.body.host}/notify`, { method: "POST" });
  return { status: r.status };
});

fastify.route({
  method: "GET",
  url: "/route",
  handler: async (request, reply) => {
    // ruleid: vygl.javascript.fastify.ssrf-outbound-request
    return (await fetch(request.query.target)).status;
  },
});

fastify.get("/allowlisted", async (request, reply) => {
  const u = new URL(String(request.query.url));
  if (!ALLOWED.has(u.hostname)) return reply.code(400).send();
  // todook: vygl.javascript.fastify.ssrf-outbound-request
  return (await fetch(u.toString(), { redirect: "manual" })).status;
});

fastify.get("/client", async (request, reply) => {
  const client = axios.create({ timeout: 2000 });
  // todoruleid: vygl.javascript.fastify.ssrf-outbound-request
  return (await client.get(request.query.url)).data;
});

fastify.get("/health", async () => {
  // ok: vygl.javascript.fastify.ssrf-outbound-request
  return (await fetch("https://api.example.org/health")).status;
});
