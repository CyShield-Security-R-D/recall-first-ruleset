function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.execa-command-injection-audit
  execa.command(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.execa-command-injection-audit
  execa.command("safe");
}
