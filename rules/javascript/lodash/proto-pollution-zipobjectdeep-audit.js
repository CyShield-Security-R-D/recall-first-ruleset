function bad(taint) {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep-audit
  l.zipObjectDeep(taint);
}

function good() {
  // ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep-audit
  l.zipObjectDeep("safe");
}
