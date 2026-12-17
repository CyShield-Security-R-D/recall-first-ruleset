function bad(taint) {
  // ruleid: vygl.typescript.nextjs.route-handler-path-traversal-audit
  fs.readFile(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.route-handler-path-traversal-audit
  fs.readFile("safe");
}
