// ---- ok: ctx-shaped access on a NON-ctx object at top level (old unanchored rule would flag) ----
const cfg = loadConfig();
// ok: vygl.javascript.koa.eval-on-request
eval(cfg.query.expr);

module.exports = async (ctx) => {
  // ruleid: vygl.javascript.koa.eval-on-request
  eval(ctx.query.expr);

  // ruleid: vygl.javascript.koa.eval-on-request
  const f = new Function(ctx.request.body.code);

  // ok: vygl.javascript.koa.eval-on-request
  const data = JSON.parse(ctx.request.body.payload);

  // ---- sanitized flows ----

  // ok: vygl.javascript.koa.eval-on-request
  eval("x = " + Number(ctx.query.n));

  // ok: vygl.javascript.koa.eval-on-request
  const g = new Function("return " + parseInt(ctx.request.body.n, 10));
};

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.eval-on-request
    eval(s.query.text);
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.eval-on-request
    eval(item.params.id);
    return next;
  });
}

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
router.post("/mw-calc", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.eval-on-request
  eval(c.query.expr);
});

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.koa.eval-on-request
  eval(event.headers.expression);
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.koa.eval-on-request
  eval(event.headers.expression);
});
