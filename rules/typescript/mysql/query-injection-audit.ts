function bad(taint) {
  // ruleid: vygl.typescript.mysql.query-injection-audit
  conn.query(taint);
}

function good() {
  // ok: vygl.typescript.mysql.query-injection-audit
  conn.query("safe");
}
