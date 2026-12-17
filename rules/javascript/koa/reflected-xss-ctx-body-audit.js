function bad(taint) {
  // ruleid: vygl.javascript.koa.reflected-xss-ctx-body-audit
  ctx.res.write(taint);
}

function good() {
  // ok: vygl.javascript.koa.reflected-xss-ctx-body-audit
  ctx.res.write("safe");
}
