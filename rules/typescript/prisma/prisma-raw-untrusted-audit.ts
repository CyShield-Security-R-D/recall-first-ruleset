function bad(taint) {
  // ruleid: vygl.typescript.prisma.prisma-raw-untrusted-audit
  Prisma.raw(taint);
}

function good() {
  // ok: vygl.typescript.prisma.prisma-raw-untrusted-audit
  Prisma.raw("safe");
}
