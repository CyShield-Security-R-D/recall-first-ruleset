function bad(taint) {
  // ruleid: vygl.javascript.express.cors-reflected-origin-audit
  res.set("Access-Control-Allow-Origin", taint);
}

function good() {
  // ok: vygl.javascript.express.cors-reflected-origin-audit
  res.set("Access-Control-Allow-Origin", "safe");
}
