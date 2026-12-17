function bad(taint) {
  // ruleid: vygl.javascript.mongoose.query-operator-injection-audit
  call.find(taint);
}

function good() {
  // ok: vygl.javascript.mongoose.query-operator-injection-audit
  call.find("safe");
}
