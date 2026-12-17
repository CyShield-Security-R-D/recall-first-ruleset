const fastify = require("fastify")();
const User = require("./models/user");
const prisma = require("./prisma");

fastify.post("/users", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.mass-assignment
  const user = await User.create(req.body);
  return user;
});

fastify.post("/users-orm", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.mass-assignment
  const u = new User(req.body);
  return u;
});

fastify.post("/users-prisma", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.mass-assignment
  return prisma.user.create({ data: req.body });
});

const _ = require("lodash");
const lodash = require("lodash");

fastify.post("/users-safe", async (req, reply) => {
  // ok: vygl.javascript.fastify.mass-assignment
  const user = await User.create(_.pick(req.body, ["email", "name"]));
  return user;
});

fastify.post("/users-safe-lodash", async (req, reply) => {
  // ok: vygl.javascript.fastify.mass-assignment
  const user = await User.create(lodash.pick(req.body, ["email", "name"]));
  return user;
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.mass-assignment
User.create(cfg.body);

module.exports = fastify;

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.mass-assignment
    User.create(comment.body);
    return index;
  });
}

fastify.post("/digest", async (req, reply) => {
  // hash.update(data) is not a model write, new URL(...) is not a model
  // ok: vygl.javascript.fastify.mass-assignment
  const digest = crypto.createHash("sha256").update(req.body).digest("hex");
  // ok: vygl.javascript.fastify.mass-assignment
  const hash = hasher.update(req.body);
  // ok: vygl.javascript.fastify.mass-assignment
  const target = new URL(req.body);
  return { digest, hash, target };
});

fastify.put("/assignments/:id", async (req, reply) => {
  // a model whose name merely contains a crypto word is still a model
  // ruleid: vygl.javascript.fastify.mass-assignment
  await Assignment.update(req.body, { where: { id: req.params.id } });
  // ruleid: vygl.javascript.fastify.mass-assignment
  await Design.update(req.body);
  // ok: vygl.javascript.fastify.mass-assignment
  const mac = bodyHmac.update(req.body);
  return { mac };
});

// --- review pass 2: a hook registered inline is a request handler too, whatever its
// parameters are called; a two-parameter callback of an unrelated method is not ---
fastify.addHook('preHandler', async (q, r) => {
  // ruleid: vygl.javascript.fastify.mass-assignment
  const user = await User.create(q.body);
  return user;
});
items.forEach(async (q, r) => {
  // ok: vygl.javascript.fastify.mass-assignment
  const user = await User.create(q.body);
  return user;
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.mass-assignment
    return User.create(q.body);
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.mass-assignment
    return User.create(job.body);
  },
};

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.fastify.mass-assignment
  const user = await User.create(payload);
  return user;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.fastify.mass-assignment
  const user = await User.create(payload);
  return user;
});
