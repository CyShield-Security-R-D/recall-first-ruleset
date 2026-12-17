function bad(taint) {
  // ruleid: vygl.typescript.typeorm.raw-query-injection-audit
  runner.query(taint);
}

function good() {
  // ok: vygl.typescript.typeorm.raw-query-injection-audit
  runner.query("safe");
}
