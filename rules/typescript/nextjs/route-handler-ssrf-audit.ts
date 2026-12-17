function bad(taint) {
  // ruleid: vygl.typescript.nextjs.route-handler-ssrf-audit
  fetch(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.route-handler-ssrf-audit
  fetch("safe");
}
