function bad(taint) {
  // ruleid: vygl.javascript.koa.nosql-injection-audit
  col.find(taint);
}

function good() {
  // ok: vygl.javascript.koa.nosql-injection-audit
  col.find("safe");
}
