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
