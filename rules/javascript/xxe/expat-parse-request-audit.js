function bad(taint) {
  // ruleid: vygl.javascript.xxe.expat-parse-request-audit
  parser.parse(taint);
}

function good() {
  // ok: vygl.javascript.xxe.expat-parse-request-audit
  parser.parse("safe");
}
