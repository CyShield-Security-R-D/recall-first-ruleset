function bad(taint) {
  // ruleid: vygl.typescript.pg-promise.query-injection-audit
  db.any(taint);
}

function good() {
  // ok: vygl.typescript.pg-promise.query-injection-audit
  db.any("safe");
}
