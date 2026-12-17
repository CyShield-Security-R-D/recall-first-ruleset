function bad(taint) {
  // ruleid: vygl.typescript.angular.bypass-security-trust-html-untrusted-audit
  s.bypassSecurityTrustHtml(taint);
}

function good() {
  // ok: vygl.typescript.angular.bypass-security-trust-html-untrusted-audit
  s.bypassSecurityTrustHtml("safe");
}
