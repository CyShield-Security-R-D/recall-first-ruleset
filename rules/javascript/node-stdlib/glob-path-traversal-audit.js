function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.glob-path-traversal-audit
  glob(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.glob-path-traversal-audit
  glob("safe");
}
