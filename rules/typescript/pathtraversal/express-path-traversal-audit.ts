function bad(taint) {
  // ruleid: vygl.typescript.pathtraversal.express-path-traversal-audit
  fs.readFile(taint);
}

function good() {
  // ok: vygl.typescript.pathtraversal.express-path-traversal-audit
  fs.readFile("safe");
}
