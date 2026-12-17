function bad(taint) {
  // ruleid: vygl.javascript.fastify.sql-string-injection-audit
  db.executeMany(taint);
}

function good() {
  // ok: vygl.javascript.fastify.sql-string-injection-audit
  db.executeMany("safe");
}
