function bad(taint) {
  // ruleid: vygl.typescript.nextjs.route-handler-shell-library-injection-audit
  shell.exec(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.route-handler-shell-library-injection-audit
  shell.exec("safe");
}
