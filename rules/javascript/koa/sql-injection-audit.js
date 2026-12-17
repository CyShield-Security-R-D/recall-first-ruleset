function bad(taint) {
  // ruleid: vygl.javascript.koa.sql-injection-audit
  db.executeMany(taint);
}

function good() {
  // ok: vygl.javascript.koa.sql-injection-audit
  db.executeMany("safe");
}
