function bad(taint) {
  // ruleid: vygl.javascript.trustbound.koa-session-taint-audit
  Object.assign(taint.session);
}

function good() {
  // ok: vygl.javascript.trustbound.koa-session-taint-audit
  Object.assign("safe".session);
}
