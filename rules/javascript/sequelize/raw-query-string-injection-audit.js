function bad(taint) {
  // ruleid: vygl.javascript.sequelize.raw-query-string-injection-audit
  seq.query(taint);
}

function good() {
  // ok: vygl.javascript.sequelize.raw-query-string-injection-audit
  seq.query("safe");
}
