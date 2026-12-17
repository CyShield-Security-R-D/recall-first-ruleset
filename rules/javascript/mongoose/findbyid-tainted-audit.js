function bad(taint) {
  // ruleid: vygl.javascript.mongoose.findbyid-tainted-audit
  call.findById(taint);
}

function good() {
  // ok: vygl.javascript.mongoose.findbyid-tainted-audit
  call.findById("safe");
}
