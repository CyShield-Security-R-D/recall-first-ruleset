function bad(taint) {
  // ruleid: vygl.typescript.nextjs.route-handler-sql-injection-audit
  db.query(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.route-handler-sql-injection-audit
  db.query("safe");
}
