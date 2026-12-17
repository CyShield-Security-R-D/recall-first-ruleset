function bad(taint) {
  // ruleid: vygl.javascript.mssql.request-query-injection-audit
  rq.query(taint);
}

function good() {
  // ok: vygl.javascript.mssql.request-query-injection-audit
  rq.query("safe");
}
