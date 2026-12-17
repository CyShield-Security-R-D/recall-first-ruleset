function bad(taint) {
  // ruleid: vygl.javascript.sequelize.typeorm-querybuilder-where-injection-audit
  qb.where(taint);
}

function good() {
  // ok: vygl.javascript.sequelize.typeorm-querybuilder-where-injection-audit
  qb.where("safe");
}
