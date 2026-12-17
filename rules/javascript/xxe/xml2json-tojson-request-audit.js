function bad(taint) {
  // ruleid: vygl.javascript.xxe.xml2json-tojson-request-audit
  x2j.toJson(taint);
}

function good() {
  // ok: vygl.javascript.xxe.xml2json-tojson-request-audit
  x2j.toJson("safe");
}
