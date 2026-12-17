function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.fs-path-traversal-audit
  fs.readFile(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.fs-path-traversal-audit
  fs.readFile("safe");
}
