// ---- ok: ctx-shaped access on a NON-ctx object at top level (old unanchored rule would flag) ----
const cfg = loadConfig();
// ok: vygl.javascript.koa.ssti-render
cfg.render(cfg.query.template, {});

module.exports = async (ctx) => {
  // ruleid: vygl.javascript.koa.ssti-render
  await ctx.render(ctx.query.template, { user: ctx.state.user });

  // ok: vygl.javascript.koa.ssti-render
  await ctx.render('profile', { name: ctx.query.name });
};
