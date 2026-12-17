function bad(taint) {
  // ruleid: vygl.javascript.express.sql-injection-string-concat-audit
  db.executeMany(taint);
}

function good() {
  // ok: vygl.javascript.express.sql-injection-string-concat-audit
  db.executeMany("safe");
}
