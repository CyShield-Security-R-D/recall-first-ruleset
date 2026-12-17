function bad(taint) {
  // ruleid: vygl.typescript.nestjs.child-process-command-injection-audit
  exec(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.child-process-command-injection-audit
  exec("safe");
}
