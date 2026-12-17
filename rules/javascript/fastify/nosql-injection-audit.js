function bad(taint) {
  // ruleid: vygl.javascript.fastify.nosql-injection-audit
  col.find(taint);
}

function good() {
  // ok: vygl.javascript.fastify.nosql-injection-audit
  col.find("safe");
}
