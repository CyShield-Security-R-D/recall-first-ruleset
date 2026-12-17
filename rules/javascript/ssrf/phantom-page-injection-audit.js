function bad(taint) {
  // ruleid: vygl.javascript.ssrf.phantom-page-injection-audit
  page.open(taint);
}

function good() {
  // ok: vygl.javascript.ssrf.phantom-page-injection-audit
  page.open("safe");
}
