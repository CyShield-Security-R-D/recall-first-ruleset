function bad(taint) {
  // ruleid: vygl.typescript.nestjs.shell-library-command-injection-audit
  shell.exec(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.shell-library-command-injection-audit
  shell.exec("safe");
}
