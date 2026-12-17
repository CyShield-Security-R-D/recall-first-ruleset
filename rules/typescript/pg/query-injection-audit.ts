function bad(taint) {
  // ruleid: vygl.typescript.pg.query-injection-audit
  client.query(taint);
}

function good() {
  // ok: vygl.typescript.pg.query-injection-audit
  client.query("safe");
}
