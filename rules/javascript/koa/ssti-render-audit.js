function bad(taint) {
  // ruleid: vygl.javascript.koa.ssti-render-audit
  ctx.render(taint);
}

function good() {
  // ok: vygl.javascript.koa.ssti-render-audit
  ctx.render("safe");
}
