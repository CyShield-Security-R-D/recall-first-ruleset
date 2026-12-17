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
