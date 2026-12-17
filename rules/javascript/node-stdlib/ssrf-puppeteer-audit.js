function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.ssrf-puppeteer-audit
  page.goto(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.ssrf-puppeteer-audit
  page.goto("safe");
}
