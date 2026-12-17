function bad(taint) {
  // ruleid: vygl.typescript.nextjs.route-handler-command-injection-audit
  cp.exec(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.route-handler-command-injection-audit
  cp.exec("safe");
}
