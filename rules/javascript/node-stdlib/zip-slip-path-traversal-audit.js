function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.zip-slip-path-traversal-audit
  fs.writeFile(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.zip-slip-path-traversal-audit
  fs.writeFile("safe");
}
