function bad(taint) {
  // ruleid: vygl.typescript.pathtraversal.dynamic-require-path-traversal-audit
  require(taint);
}

function good() {
  // ok: vygl.typescript.pathtraversal.dynamic-require-path-traversal-audit
  require("safe");
}
