const fastify = require("fastify")();
const serialize = require("node-serialize");
const yaml = require("js-yaml");

fastify.post("/restore", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.unsafe-deserialization
  const obj = serialize.unserialize(req.body.state);
  return obj;
});

fastify.post("/config", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.unsafe-deserialization
  const cfg = yaml.load(req.body.yaml);
  return cfg;
});

fastify.post("/safe-config", async (req, reply) => {
  // ok: vygl.javascript.fastify.unsafe-deserialization
  const cfg = JSON.parse(req.body.json);
  return cfg;
});

fastify.post("/safe-yaml", async (req, reply) => {
  const literal = "name: app\nport: 8080";
  // ok: vygl.javascript.fastify.unsafe-deserialization
  return yaml.load(literal);
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.unsafe-deserialization
serialize.unserialize(cfg.body.state);

module.exports = fastify;

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.unsafe-deserialization
    yaml.load(comment.body);
    return index;
  });
}

// --- review pass 2: a hook registered inline is a request handler too, whatever its
// parameters are called; a two-parameter callback of an unrelated method is not ---
fastify.addHook('preHandler', async (q, r) => {
  // ruleid: vygl.javascript.fastify.unsafe-deserialization
  const obj = serialize.unserialize(q.body.state);
  return obj;
});
items.forEach(async (q, r) => {
  // ok: vygl.javascript.fastify.unsafe-deserialization
  const obj = serialize.unserialize(q.body.state);
  return obj;
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.unsafe-deserialization
    return yaml.load(q.body.yaml);
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.unsafe-deserialization
    return yaml.load(job.body.yaml);
  },
};

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.fastify.unsafe-deserialization
  const obj = serialize.unserialize(payload.state);
  return obj;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.fastify.unsafe-deserialization
  const obj = serialize.unserialize(payload.state);
  return obj;
});
