function bad(taint) {
  // ruleid: vygl.javascript.lodash.template-injection-audit
  l.template(taint);
}

function good() {
  // ok: vygl.javascript.lodash.template-injection-audit
  l.template("safe");
}
