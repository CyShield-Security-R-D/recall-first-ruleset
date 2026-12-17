function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection-audit
  exec(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection-audit
  exec("safe");
}
