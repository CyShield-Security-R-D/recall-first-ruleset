function bad(taint) {
  // ruleid: vygl.javascript.trustbound.nestjs-session-taint-audit
  session.set(taint);
}

function good() {
  // ok: vygl.javascript.trustbound.nestjs-session-taint-audit
  session.set("safe");
}
