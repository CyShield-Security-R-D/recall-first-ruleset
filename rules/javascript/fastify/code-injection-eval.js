const fastify = require("fastify")();
const vm = require("vm");

fastify.post("/calc", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.code-injection-eval
  const result = eval(req.body.expr);
  return { result };
});

fastify.post("/run", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.code-injection-eval
  const fn = new Function("ctx", req.body.code);
  return fn({});
});

fastify.get("/sandbox", async (req, reply) => {
  // ruleid: vygl.javascript.fastify.code-injection-eval
  return vm.runInNewContext(req.query.script);
});

fastify.post("/safe-calc", async (req, reply) => {
  const ops = { add: (a, b) => a + b, sub: (a, b) => a - b };
  const op = ops[req.body.op];
  // ok: vygl.javascript.fastify.code-injection-eval
  return op ? op(1, 2) : null;
});

fastify.post("/calc-num", async (req, reply) => {
  // ok: vygl.javascript.fastify.code-injection-eval
  return eval(Number(req.body.expr));
});

fastify.post("/calc-int", async (req, reply) => {
  // ok: vygl.javascript.fastify.code-injection-eval
  return eval(parseInt(req.body.count, 10));
});

// Not a Fastify request object, and outside any handler: must NOT be flagged.
const cfg = loadConfig();
// ok: vygl.javascript.fastify.code-injection-eval
eval(cfg.body.expr);

module.exports = fastify;

// --- precision audit ---
// A two-parameter callback is not a Fastify handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.fastify.code-injection-eval
    eval(comment.body);
    return index;
  });
}

fastify.post("/jobs", async (req, reply) => {
  // `run` on a job queue is not vm2's vm.run(code)
  // ok: vygl.javascript.fastify.code-injection-eval
  await jobQueue.run(req.body.job);
  return { queued: true };
});

// --- review pass 2: a VM by construction, whatever the variable is called ---
fastify.post("/review-vm-inline", async (request, reply) => {
  // ruleid: vygl.javascript.fastify.code-injection-eval
  return new VM().run(request.body.code);
});
fastify.post("/review-vm-named", async (request, reply) => {
  const runner = new NodeVM({ console: "off" });
  // ruleid: vygl.javascript.fastify.code-injection-eval
  return runner.run(request.body.code);
});
fastify.post("/review-queue", async (request, reply) => {
  const runner = new JobQueue();
  // ok: vygl.javascript.fastify.code-injection-eval
  return runner.run(request.body.job);
});

// --- review pass 2: a hook registered inline is a request handler too, whatever its
// parameters are called; a two-parameter callback of an unrelated method is not ---
fastify.addHook('preHandler', async (q, r) => {
  // ruleid: vygl.javascript.fastify.code-injection-eval
  const result = eval(q.body.expr);
  return { result };
});
items.forEach(async (q, r) => {
  // ok: vygl.javascript.fastify.code-injection-eval
  const result = eval(q.body.expr);
  return { result };
});

// --- review pass 3: shorthand route declaration, fastify.get(path, { schema, handler }),
// is an inline registration whatever the handler parameters are called ---
fastify.post("/review-shorthand", {
  schema: {},
  handler: async (q, r) => {
    // ruleid: vygl.javascript.fastify.code-injection-eval
    return eval(q.body.expr);
  },
});

// the same key on an object that is not a route declaration is not a handler
const reviewQueueWorker = {
  handler: async (job, done) => {
    // ok: vygl.javascript.fastify.code-injection-eval
    return eval(job.body.expr);
  },
};

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.fastify.code-injection-eval
  const result = eval(payload.expr);
  return { result };
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.fastify.code-injection-eval
  const result = eval(payload.expr);
  return { result };
});
