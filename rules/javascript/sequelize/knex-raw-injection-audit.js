function bad(taint) {
  // ruleid: vygl.javascript.sequelize.knex-raw-injection-audit
  k.raw(taint);
}

function good() {
  // ok: vygl.javascript.sequelize.knex-raw-injection-audit
  k.raw("safe");
}
