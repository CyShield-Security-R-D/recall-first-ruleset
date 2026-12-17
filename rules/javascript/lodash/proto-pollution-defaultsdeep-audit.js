function bad(taint) {
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep-audit
  l.defaultsDeep(taint);
}

function good() {
  // ok: vygl.javascript.lodash.proto-pollution-defaultsdeep-audit
  l.defaultsDeep("safe");
}
