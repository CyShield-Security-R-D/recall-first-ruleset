function bad(taint) {
  // ruleid: vygl.typescript.knex.raw-injection-audit
  knex.raw(taint);
}

function good() {
  // ok: vygl.typescript.knex.raw-injection-audit
  knex.raw("safe");
}
