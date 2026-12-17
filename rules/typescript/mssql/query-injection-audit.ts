function bad(taint) {
  // ruleid: vygl.typescript.mssql.query-injection-audit
  req2.query(taint);
}

function good() {
  // ok: vygl.typescript.mssql.query-injection-audit
  req2.query("safe");
}
