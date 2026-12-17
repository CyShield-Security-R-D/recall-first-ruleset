function bad(taint) {
  // ruleid: vygl.javascript.express.eval-on-request-audit
  eval(taint);
}

function good() {
  // ok: vygl.javascript.express.eval-on-request-audit
  eval("safe");
}
