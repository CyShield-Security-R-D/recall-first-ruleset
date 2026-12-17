function bad(taint) {
  // ruleid: vygl.javascript.fastify.code-injection-eval-audit
  eval(taint);
}

function good() {
  // ok: vygl.javascript.fastify.code-injection-eval-audit
  eval("safe");
}
