function bad(taint) {
  // ruleid: vygl.javascript.express.nosql-injection-audit
  col.find(taint);
}

function good() {
  // ok: vygl.javascript.express.nosql-injection-audit
  col.find("safe");
}
