function bad(taint) {
  // ruleid: vygl.javascript.trustbound.hapi-session-taint-audit
  req.yar.set(taint);
}

function good() {
  // ok: vygl.javascript.trustbound.hapi-session-taint-audit
  req.yar.set("safe");
}
