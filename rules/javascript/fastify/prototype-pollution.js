const fastify = require("fastify")();
const _ = require("lodash");

const config = { theme: "light" };

fastify.post("/settings", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.prototype-pollution
  _.merge(config, req.body);
  return config;
});

fastify.post("/settings2", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.prototype-pollution
  _.defaultsDeep(config, req.body);
  return config;
});

fastify.post("/patch", async (req, reply) => {
  const target = {};
  // ruleid: vygl.javascript.fastify.prototype-pollution
  Object.assign(target, req.body);
  return target;
});

fastify.post("/safe-pick", async (req, reply) => {
  // ok: vygl.javascript.fastify.prototype-pollution
  const next = { theme: req.body.theme, lang: req.body.lang };
  return next;
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.prototype-pollution
_.merge(config, cfg.body);

module.exports = fastify;

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.prototype-pollution
    _.merge(config, comment.body);
    return index;
  });
}

fastify.post("/view", async (req, reply) => {
  // the request body is only the merge TARGET here; nothing attacker-shaped is merged in
  // ok: vygl.javascript.fastify.prototype-pollution
  return _.merge(req.body, DEFAULTS);
});

// --- review pass 2: a hook registered inline is a request handler too, whatever its
// parameters are called; a two-parameter callback of an unrelated method is not ---
fastify.addHook('preHandler', async (q, r) => {
  // ruleid: vygl.javascript.fastify.prototype-pollution
  _.merge(config, q.body);
  return config;
});
items.forEach(async (q, r) => {
  // ok: vygl.javascript.fastify.prototype-pollution
  _.merge(config, q.body);
  return config;
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.prototype-pollution
    return _.merge({}, q.body);
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.prototype-pollution
    return _.merge({}, job.body);
  },
};

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.fastify.prototype-pollution
  _.merge(config, payload);
  return config;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.fastify.prototype-pollution
  _.merge(config, payload);
  return config;
});
