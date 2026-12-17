function bad(taint) {
  // ruleid: vygl.javascript.mongoose.aggregate-pipeline-injection-audit
  call.aggregate(taint);
}

function good() {
  // ok: vygl.javascript.mongoose.aggregate-pipeline-injection-audit
  call.aggregate("safe");
}
