function bad(taint) {
  // ruleid: vygl.javascript.sequelize.typeorm-raw-query-injection-audit
  mgr.query(taint);
}

function good() {
  // ok: vygl.javascript.sequelize.typeorm-raw-query-injection-audit
  mgr.query("safe");
}
