function bad(taint) {
  // ruleid: vygl.javascript.koa.open-redirect-audit
  ctx.redirect(taint);
}

function good() {
  // ok: vygl.javascript.koa.open-redirect-audit
  ctx.redirect("safe");
}
