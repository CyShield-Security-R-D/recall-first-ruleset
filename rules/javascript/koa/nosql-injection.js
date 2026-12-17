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
