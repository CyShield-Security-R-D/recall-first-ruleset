function bad(taint) {
  // ruleid: vygl.javascript.express.command-injection-audit
  child_process.exec(taint);
}

function good() {
  // ok: vygl.javascript.express.command-injection-audit
  child_process.exec("safe");
}
