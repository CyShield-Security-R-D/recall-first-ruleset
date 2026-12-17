function bad(taint) {
  // ruleid: vygl.javascript.lodash.proto-pollution-merge-audit
  l.merge(taint);
}

function good() {
  // ok: vygl.javascript.lodash.proto-pollution-merge-audit
  l.merge("safe");
}
