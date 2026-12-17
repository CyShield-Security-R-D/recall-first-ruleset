function bad(taint) {
  // ruleid: vygl.typescript.sequelize.raw-query-injection-audit
  seq.query(taint);
}

function good() {
  // ok: vygl.typescript.sequelize.raw-query-injection-audit
  seq.query("safe");
}
