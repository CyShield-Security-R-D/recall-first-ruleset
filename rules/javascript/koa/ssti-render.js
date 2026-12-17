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

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.ssti-render
    ctx2.render(s.query.text);
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.ssti-render
    ctx2.render(item.params.id);
    return next;
  });
}

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
router.get("/mw-page", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.ssti-render
  await c.render(c.query.template, {});
});

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.koa.ssti-render
  return ejs.render(event.headers.template, {});
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.koa.ssti-render
  return ejs.render(event.headers.template, {});
});
