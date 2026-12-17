function bad(taint) {
  // ruleid: vygl.typescript.nestjs.higher-level-fetcher-ssrf-audit
  page.goto(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.higher-level-fetcher-ssrf-audit
  page.goto("safe");
}
