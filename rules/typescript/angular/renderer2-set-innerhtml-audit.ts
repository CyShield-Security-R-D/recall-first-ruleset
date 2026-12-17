function bad(taint) {
  // ruleid: vygl.typescript.angular.renderer2-set-innerhtml-audit
  r.setProperty(taint, "innerHTML", x);
}

function good() {
  // ok: vygl.typescript.angular.renderer2-set-innerhtml-audit
  r.setProperty("safe", "innerHTML", x);
}
