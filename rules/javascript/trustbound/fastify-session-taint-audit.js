function bad(taint) {
  // ruleid: vygl.javascript.trustbound.fastify-session-taint-audit
  req.session.set(taint);
}

function good() {
  // ok: vygl.javascript.trustbound.fastify-session-taint-audit
  req.session.set("safe");
}
