function bad(taint) {
  // ruleid: vygl.typescript.drizzle.sql-raw-injection-audit
  sql.raw(taint);
}

function good() {
  // ok: vygl.typescript.drizzle.sql-raw-injection-audit
  sql.raw("safe");
}
