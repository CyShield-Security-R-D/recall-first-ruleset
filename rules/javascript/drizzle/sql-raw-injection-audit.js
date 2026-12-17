function bad(taint) {
  // ruleid: vygl.javascript.drizzle.sql-raw-injection-audit
  sql.raw(taint);
}

function good() {
  // ok: vygl.javascript.drizzle.sql-raw-injection-audit
  sql.raw("safe");
}
