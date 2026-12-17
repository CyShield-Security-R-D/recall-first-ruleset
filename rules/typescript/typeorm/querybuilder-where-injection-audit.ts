function bad(taint) {
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection-audit
  qb.where(taint);
}

function good() {
  // ok: vygl.typescript.typeorm.querybuilder-where-injection-audit
  qb.where("safe");
}
