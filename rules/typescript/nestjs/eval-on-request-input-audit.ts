function bad(taint) {
  // ruleid: vygl.typescript.nestjs.eval-on-request-input-audit
  eval(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.eval-on-request-input-audit
  eval("safe");
}
