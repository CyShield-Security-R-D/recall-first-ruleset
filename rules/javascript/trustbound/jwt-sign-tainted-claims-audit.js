function bad(taint) {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims-audit
  jwt.sign(taint);
}

function good() {
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims-audit
  jwt.sign("safe");
}
