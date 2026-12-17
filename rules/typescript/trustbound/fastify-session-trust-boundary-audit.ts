function bad(taint) {
  // ruleid: vygl.typescript.trustbound.fastify-session-trust-boundary-audit
  req.session.set(taint);
}

function good() {
  // ok: vygl.typescript.trustbound.fastify-session-trust-boundary-audit
  req.session.set("safe");
}
