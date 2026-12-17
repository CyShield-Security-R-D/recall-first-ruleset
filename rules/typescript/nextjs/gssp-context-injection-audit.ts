function bad(taint) {
  // ruleid: vygl.typescript.nextjs.gssp-context-injection-audit
  db.query(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.gssp-context-injection-audit
  db.query("safe");
}
