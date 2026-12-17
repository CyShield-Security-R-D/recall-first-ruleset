function bad(taint) {
  // ruleid: vygl.javascript.mongoose.query-where-builder-injection-audit
  call.where(taint);
}

function good() {
  // ok: vygl.javascript.mongoose.query-where-builder-injection-audit
  call.where("safe");
}
