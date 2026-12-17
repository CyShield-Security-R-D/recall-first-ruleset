function bad(taint) {
  // ruleid: vygl.typescript.trustbound.global-cache-trust-boundary-audit
  app.set(taint);
}

function good() {
  // ok: vygl.typescript.trustbound.global-cache-trust-boundary-audit
  app.set("safe");
}
