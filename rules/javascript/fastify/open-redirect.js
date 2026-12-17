const fastify = require("fastify")();

fastify.get("/go", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.open-redirect
  reply.redirect(req.query.next);
});

fastify.post("/login", async (req, reply) => {
  const dest = req.body.returnTo;
  // ruleid: vygl.javascript.fastify.open-redirect
  reply.redirect(302, dest);
});

fastify.get("/out", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.open-redirect
  reply.header("location", req.query.url).code(302).send();
});

fastify.get("/home", async (req, reply) => {
  // ok: vygl.javascript.fastify.open-redirect
  reply.redirect("/dashboard");
});

fastify.get("/safe-go", async (req, reply) => {
  // ok: vygl.javascript.fastify.open-redirect
  reply.redirect("/dashboard");
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
const resp = getReply();
// ok: vygl.javascript.fastify.open-redirect
resp.redirect(cfg.query.next);

module.exports = fastify;

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.open-redirect
    response.redirect(comment.body);
    return index;
  });
}

fastify.get("/item/:id", async (req, reply) => {
  // fixed local path prefix: the target cannot leave this site
  // ok: vygl.javascript.fastify.open-redirect
  reply.redirect("/items/" + req.params.id);
});
fastify.get("/slash", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.open-redirect
  reply.redirect("/" + req.query.next);
});

// --- review pass 2: a hook registered inline is a request handler too, whatever its
// parameters are called; a two-parameter callback of an unrelated method is not ---
fastify.addHook('preHandler', async (q, r) => {
  // ruleid: vygl.javascript.fastify.open-redirect
  r.redirect(q.query.next);
});
items.forEach(async (q, r) => {
  // ok: vygl.javascript.fastify.open-redirect
  r.redirect(q.query.next);
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.open-redirect
    r.redirect(q.query.next);
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.open-redirect
    done.redirect(job.query.next);
  },
};
