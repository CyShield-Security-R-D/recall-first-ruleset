function bad(taint) {
  // ruleid: vygl.typescript.trustbound.express-req-user-identity-spoof-audit
  Object.assign(taint.user);
}

function good() {
  // ok: vygl.typescript.trustbound.express-req-user-identity-spoof-audit
  Object.assign("safe".user);
}
