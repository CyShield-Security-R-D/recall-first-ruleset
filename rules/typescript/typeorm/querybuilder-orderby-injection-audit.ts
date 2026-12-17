function bad(taint) {
  // ruleid: vygl.typescript.typeorm.querybuilder-orderby-injection-audit
  qb.orderBy(taint);
}

function good() {
  // ok: vygl.typescript.typeorm.querybuilder-orderby-injection-audit
  qb.orderBy("safe");
}
