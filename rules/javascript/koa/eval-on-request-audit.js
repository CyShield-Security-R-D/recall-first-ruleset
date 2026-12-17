function bad(taint) {
  // ruleid: vygl.javascript.koa.eval-on-request-audit
  eval(taint);
}

function good() {
  // ok: vygl.javascript.koa.eval-on-request-audit
  eval("safe");
}
