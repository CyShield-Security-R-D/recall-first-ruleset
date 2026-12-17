function bad(taint) {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports-audit
  l.template(taint, opts);
}

function good() {
  // ok: vygl.javascript.lodash.template-dynamic-imports-audit
  l.template("safe", opts);
}
