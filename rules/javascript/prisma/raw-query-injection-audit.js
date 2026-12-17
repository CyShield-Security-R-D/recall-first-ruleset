function bad(taint) {
  // ruleid: vygl.javascript.prisma.raw-query-injection-audit
  prisma.raw(taint);
}

function good() {
  // ok: vygl.javascript.prisma.raw-query-injection-audit
  prisma.raw("safe");
}
