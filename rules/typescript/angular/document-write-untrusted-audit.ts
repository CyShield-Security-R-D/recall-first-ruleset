function bad(taint) {
  // ruleid: vygl.typescript.angular.document-write-untrusted-audit
  document.write(taint);
}

function good() {
  // ok: vygl.typescript.angular.document-write-untrusted-audit
  document.write("safe");
}
