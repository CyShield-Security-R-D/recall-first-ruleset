// ---- ok: ctx-shaped access on a NON-ctx object at top level (old unanchored rule would flag) ----
const cfg = loadConfig();
// ok: vygl.javascript.koa.open-redirect
cfg.redirect(cfg.query.next);

module.exports = async (ctx) => {
  // ruleid: vygl.javascript.koa.open-redirect
  ctx.redirect(ctx.query.next);

  // ruleid: vygl.javascript.koa.open-redirect
  ctx.redirect(ctx.request.body.returnTo);

  // ok: vygl.javascript.koa.open-redirect
  ctx.redirect('/dashboard');

  const allow = { home: '/home' };
  // ok: vygl.javascript.koa.open-redirect
  ctx.redirect(allow[ctx.query.dest]);
};
