function bad(taint) {
  // ruleid: vygl.javascript.sequelize.literal-injection-audit
  s.literal(taint);
}

function good() {
  // ok: vygl.javascript.sequelize.literal-injection-audit
  s.literal("safe");
}
