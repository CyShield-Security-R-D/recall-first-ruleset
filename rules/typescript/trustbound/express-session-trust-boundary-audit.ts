function bad(taint) {
  // ruleid: vygl.typescript.trustbound.express-session-trust-boundary-audit
  Object.assign(taint.session);
}

function good() {
  // ok: vygl.typescript.trustbound.express-session-trust-boundary-audit
  Object.assign("safe".session);
}
