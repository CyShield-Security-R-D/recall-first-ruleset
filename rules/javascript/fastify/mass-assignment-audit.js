function bad(taint) {
  // ruleid: vygl.javascript.fastify.mass-assignment-audit
  model.create(taint);
}

function good() {
  // ok: vygl.javascript.fastify.mass-assignment-audit
  model.create("safe");
}
