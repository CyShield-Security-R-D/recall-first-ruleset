function bad(taint) {
  // ruleid: vygl.javascript.lodash.template-from-external-source-audit
  l.template(taint);
}

function good() {
  // ok: vygl.javascript.lodash.template-from-external-source-audit
  l.template("safe");
}
