function bad(taint) {
  // ruleid: vygl.typescript.nestjs.mongoose-nosql-injection-audit
  call.findOne(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.mongoose-nosql-injection-audit
  call.findOne("safe");
}
