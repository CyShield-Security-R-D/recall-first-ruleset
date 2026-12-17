function bad(taint) {
  // ruleid: vygl.javascript.mongoose.distinct-field-injection-audit
  call.distinct(taint, filter);
}

function good() {
  // ok: vygl.javascript.mongoose.distinct-field-injection-audit
  call.distinct("safe", filter);
}
