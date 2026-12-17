function bad(taint) {
  // ruleid: vygl.typescript.nextjs.route-handler-nosql-injection-audit
  col.find(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.route-handler-nosql-injection-audit
  col.find("safe");
}
