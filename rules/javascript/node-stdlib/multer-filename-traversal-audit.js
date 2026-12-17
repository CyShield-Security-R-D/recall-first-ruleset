function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.multer-filename-traversal-audit
  fs.writeFile(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.multer-filename-traversal-audit
  fs.writeFile("safe");
}
