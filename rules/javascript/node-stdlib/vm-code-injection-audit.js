function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.vm-code-injection-audit
  vm.runInNewContext(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.vm-code-injection-audit
  vm.runInNewContext("safe");
}
