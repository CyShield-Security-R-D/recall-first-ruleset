function bad(taint) {
  // ruleid: vygl.typescript.nextjs.route-handler-code-injection-audit
  eval(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.route-handler-code-injection-audit
  eval("safe");
}
