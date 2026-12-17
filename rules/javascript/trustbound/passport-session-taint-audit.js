function bad(taint) {
  // ruleid: vygl.javascript.trustbound.passport-session-taint-audit
  done(null, taint);
}

function good() {
  // ok: vygl.javascript.trustbound.passport-session-taint-audit
  done(null, "safe");
}
