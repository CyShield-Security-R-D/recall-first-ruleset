function bad(taint) {
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources-audit
  l.merge(taint);
}

function good() {
  // ok: vygl.javascript.lodash.proto-pollution-extra-sources-audit
  l.merge("safe");
}
