module.exports = async (ctx) => {
  // ruleid: vygl.javascript.koa.cookie-insecure
  ctx.cookies.set('session', token);

  // ruleid: vygl.javascript.koa.cookie-insecure
  ctx.cookies.set('session', token, { httpOnly: true });

  // ok: vygl.javascript.koa.cookie-insecure
  ctx.cookies.set('session', token, { httpOnly: true, secure: true, sameSite: 'lax' });
};

// --- precision audit (framework gate) ---
// `.cookies.set(...)` on a non-Koa receiver (Next.js NextResponse, Astro,
// SvelteKit) in a file that never loads koa is not a Koa cookie.
function nextMiddleware(request) {
  const response = NextResponse.next();
  // ok: vygl.javascript.koa.cookie-insecure
  response.cookies.set('theme', request.nextUrl.searchParams.get('theme'));
  return response;
}

// the context under a prefixed name is still a Koa context
async function setSession(koaCtx, token) {
  // ruleid: vygl.javascript.koa.cookie-insecure
  koaCtx.cookies.set('session', token, { secure: true });
}
