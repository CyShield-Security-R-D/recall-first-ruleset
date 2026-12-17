function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.node-serialize-rce-audit
  s.unserialize(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.node-serialize-rce-audit
  s.unserialize("safe");
}
