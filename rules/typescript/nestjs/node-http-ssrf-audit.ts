function bad(taint) {
  // ruleid: vygl.typescript.nestjs.node-http-ssrf-audit
  fetch(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.node-http-ssrf-audit
  fetch("safe");
}
