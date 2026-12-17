function bad(taint) {
  // ruleid: vygl.javascript.injection.unsafe-format-string-audit
  console.log(taint, arg);
}

function good() {
  // ok: vygl.javascript.injection.unsafe-format-string-audit
  console.log("safe", arg);
}
