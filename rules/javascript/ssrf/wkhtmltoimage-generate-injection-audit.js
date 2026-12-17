function bad(taint) {
  // ruleid: vygl.javascript.ssrf.wkhtmltoimage-generate-injection-audit
  wk.generate(taint);
}

function good() {
  // ok: vygl.javascript.ssrf.wkhtmltoimage-generate-injection-audit
  wk.generate("safe");
}
