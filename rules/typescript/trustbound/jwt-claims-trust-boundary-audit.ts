function bad(taint) {
  // ruleid: vygl.typescript.trustbound.jwt-claims-trust-boundary-audit
  jwt.sign(taint);
}

function good() {
  // ok: vygl.typescript.trustbound.jwt-claims-trust-boundary-audit
  jwt.sign("safe");
}
