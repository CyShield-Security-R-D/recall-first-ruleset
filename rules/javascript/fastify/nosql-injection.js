const fastify = require("fastify")();
const User = require("./models/user");

fastify.post("/login", async (req, reply) => {
  const users = req.mongo.db.collection("users");
  // ruleid: vygl.javascript.fastify.nosql-injection
  const user = await users.findOne({ username: req.body.username, password: req.body.password });
  return user;
});

fastify.get("/search", async (req, reply) => {
  const col = req.mongo.db.collection("posts");
  // ruleid: vygl.javascript.fastify.nosql-injection
  return col.find({ author: req.query.author }).toArray();
});

fastify.post("/find", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.nosql-injection
  return User.findOne({ email: req.body.email });
});

fastify.get("/safe/:id", async (req, reply) => {
  const id = String(req.params.id);
  // ok: vygl.javascript.fastify.nosql-injection
  return User.findOne({ _id: id });
});

// Standalone service method (Strapi-style), not a Fastify route handler.
// The email param is a plain function argument, not Fastify request data.
const resetPasswordByEmail = async (email, password) => {
  // ok: vygl.javascript.fastify.nosql-injection
  const user = await strapi.db.query("admin::user").findOne({ where: { email } });
  return user;
};

const exists = async (attributes = {}) => {
  // ok: vygl.javascript.fastify.nosql-injection
  return (await strapi.db.query("admin::user").count({ where: attributes })) > 0;
};

module.exports = fastify;

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.nosql-injection
    users.findOne({ text: comment.body });
    return index;
  });
}

fastify.post("/pick", async (req, reply) => {
  // Array.prototype.find with a callback: no query document is built
  // ok: vygl.javascript.fastify.nosql-injection
  return req.body.items.find((it) => it.selected);
});

// --- review pass 2: a hook registered inline is a request handler too, whatever its
// parameters are called; a two-parameter callback of an unrelated method is not ---
fastify.addHook('preHandler', async (q, r) => {
  const users = q.mongo.db.collection("users");
  // ruleid: vygl.javascript.fastify.nosql-injection
  const user = await users.findOne({ username: q.body.username, password: q.body.password });
  return user;
});
items.forEach(async (q, r) => {
  const users = q.mongo.db.collection("users");
  // ok: vygl.javascript.fastify.nosql-injection
  const user = await users.findOne({ username: q.body.username, password: q.body.password });
  return user;
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.nosql-injection
    return User.findOne({ email: q.body.email });
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.nosql-injection
    return User.findOne({ email: job.body.email });
  },
};

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.fastify.nosql-injection
  const user = await User.findOne({ username: payload.username, password: payload.password });
  return user;
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.fastify.nosql-injection
  const user = await User.findOne({ username: payload.username, password: payload.password });
  return user;
});
