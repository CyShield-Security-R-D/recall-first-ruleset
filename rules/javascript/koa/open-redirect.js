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

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.open-redirect
    response.redirect(s.query.text);
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.open-redirect
    response.redirect(item.params.id);
    return next;
  });
}

router.get("/item/:id", async (ctx) => {
  // fixed local path prefix: the target cannot leave this site
  // ok: vygl.javascript.koa.open-redirect
  ctx.redirect("/items/" + ctx.params.id);
});
router.get("/slash", async (ctx) => {
  // ruleid: vygl.javascript.koa.open-redirect
  ctx.redirect("/" + ctx.query.next);
});

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
router.get("/mw-next", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.open-redirect
  c.redirect(c.query.next);
});

// --- review pass 2: tainted fallback of ctx.redirect('back', alt) ---
router.get("/review-back", async (ctx) => {
  // ruleid: vygl.javascript.koa.open-redirect
  ctx.redirect("back", ctx.query.next);
});
router.get("/review-back-fixed", async (ctx) => {
  // ok: vygl.javascript.koa.open-redirect
  ctx.redirect("back", "/home");
});
