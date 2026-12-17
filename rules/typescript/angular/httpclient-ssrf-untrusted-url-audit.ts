function bad(taint) {
  // ruleid: vygl.typescript.angular.httpclient-ssrf-untrusted-url-audit
  this.http.get(taint);
}

function good() {
  // ok: vygl.typescript.angular.httpclient-ssrf-untrusted-url-audit
  this.http.get("safe");
}
