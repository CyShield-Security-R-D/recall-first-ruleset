function bad(taint) {
  // ruleid: vygl.javascript.code-injection.require-tainted-request-audit
  require(taint);
}

function good() {
  // ok: vygl.javascript.code-injection.require-tainted-request-audit
  require("safe");
}
