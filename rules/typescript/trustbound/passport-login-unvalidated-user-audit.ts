function bad(taint) {
  // ruleid: vygl.typescript.trustbound.passport-login-unvalidated-user-audit
  req.login(taint);
}

function good() {
  // ok: vygl.typescript.trustbound.passport-login-unvalidated-user-audit
  req.login("safe");
}
