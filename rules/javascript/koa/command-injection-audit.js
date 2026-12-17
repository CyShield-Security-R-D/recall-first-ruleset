function bad(taint) {
  // ruleid: vygl.javascript.koa.command-injection-audit
  cp.exec(taint);
}

function good() {
  // ok: vygl.javascript.koa.command-injection-audit
  cp.exec("safe");
}
