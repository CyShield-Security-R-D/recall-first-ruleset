function bad(taint) {
  // ruleid: vygl.typescript.nestjs.httpservice-ssrf-audit
  http.get(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.httpservice-ssrf-audit
  http.get("safe");
}
