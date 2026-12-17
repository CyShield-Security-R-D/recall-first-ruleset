module.exports = async (ctx) => {
  // ruleid: vygl.javascript.koa.cookie-insecure
  ctx.cookies.set('session', token);

  // ruleid: vygl.javascript.koa.cookie-insecure
  ctx.cookies.set('session', token, { httpOnly: true });

  // ok: vygl.javascript.koa.cookie-insecure
  ctx.cookies.set('session', token, { httpOnly: true, secure: true, sameSite: 'lax' });
};
