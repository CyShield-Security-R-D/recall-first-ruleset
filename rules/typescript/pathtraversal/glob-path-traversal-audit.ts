function bad(taint) {
  // ruleid: vygl.typescript.pathtraversal.glob-path-traversal-audit
  glob(taint);
}

function good() {
  // ok: vygl.typescript.pathtraversal.glob-path-traversal-audit
  glob("safe");
}
