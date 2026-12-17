module.exports = async (ctx) => {
  // ruleid: vygl.javascript.koa.nosql-injection
  const u = await User.findOne({ username: ctx.request.body.username, password: ctx.request.body.password });

  // ruleid: vygl.javascript.koa.nosql-injection
  await User.find(ctx.query);

  // ok: vygl.javascript.koa.nosql-injection
  await User.findOne({ username: String(ctx.request.body.username) });
};

// ok: vygl.javascript.koa.nosql-injection
// Plain service function (no Koa ctx in scope) must not fire; strapi.db.query
// is a method call, not a tainted ctx.query source.
const resetPasswordByEmail = async (email) => {
  // ok: vygl.javascript.koa.nosql-injection
  return strapi.db.query("admin::user").findOne({ where: { email } });
};

// --- precision audit ---
// A one- or two-parameter callback is not a Koa middleware: `s.query` /
// `item.params` are fields of domain objects, not of the Koa context.
function replay(savedSearches) {
  savedSearches.forEach((s) => {
    // ok: vygl.javascript.koa.nosql-injection
    Users.findOne({ text: s.query.text });
  });
  return savedSearches.map((item, next) => {
    // ok: vygl.javascript.koa.nosql-injection
    Users.findOne({ text: item.params.id });
    return next;
  });
}

router.post("/pick", async (ctx) => {
  // Array.prototype.find with a callback: no query document is built
  // ok: vygl.javascript.koa.nosql-injection
  ctx.body = ctx.request.body.items.find((it) => it.selected);
});

// --- review pass 2: inline registration / app.use middleware, context parameter not called ctx ---
router.post("/review-inline", requireLogin, async (c) => {
  // ruleid: vygl.javascript.koa.nosql-injection
  c.body = await User.find(c.request.body);
});
app.use(async (c, next) => {
  // ruleid: vygl.javascript.koa.nosql-injection
  c.state.user = await User.findOne(c.request.body);
  await next();
});
