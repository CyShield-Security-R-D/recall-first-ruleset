function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.http-ssrf-audit
  http.get(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.http-ssrf-audit
  http.get("safe");
}
