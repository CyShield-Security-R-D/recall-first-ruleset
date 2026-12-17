function bad(taint) {
  // ruleid: vygl.typescript.trustbound.koa-session-trust-boundary-audit
  Object.assign(taint.session);
}

function good() {
  // ok: vygl.typescript.trustbound.koa-session-trust-boundary-audit
  Object.assign("safe".session);
}
