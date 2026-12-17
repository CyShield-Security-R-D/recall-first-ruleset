function bad(taint) {
  // ruleid: vygl.javascript.koa.ssrf-request-audit
  axios(taint);
}

function good() {
  // ok: vygl.javascript.koa.ssrf-request-audit
  axios("safe");
}
