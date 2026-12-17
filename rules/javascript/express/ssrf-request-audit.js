function bad(taint) {
  // ruleid: vygl.javascript.express.ssrf-request-audit
  axios(taint);
}

function good() {
  // ok: vygl.javascript.express.ssrf-request-audit
  axios("safe");
}
