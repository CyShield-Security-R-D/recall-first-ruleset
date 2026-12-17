function bad(taint) {
  // ruleid: vygl.typescript.nestjs.path-traversal-fs-audit
  fs.readFile(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.path-traversal-fs-audit
  fs.readFile("safe");
}
