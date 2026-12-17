function bad(taint) {
  // ruleid: vygl.javascript.pg-promise.raw-query-injection-audit
  db.query(taint);
}

function good() {
  // ok: vygl.javascript.pg-promise.raw-query-injection-audit
  db.query("safe");
}
