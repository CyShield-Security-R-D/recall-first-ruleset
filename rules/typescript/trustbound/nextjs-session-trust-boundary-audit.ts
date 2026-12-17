function bad(taint) {
  // ruleid: vygl.typescript.trustbound.nextjs-session-trust-boundary-audit
  Object.assign(taint);
}

function good() {
  // ok: vygl.typescript.trustbound.nextjs-session-trust-boundary-audit
  Object.assign("safe");
}
