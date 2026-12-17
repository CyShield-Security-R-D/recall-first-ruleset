function bad(taint) {
  // ruleid: vygl.javascript.fastify.ssrf-outbound-request-audit
  axios(taint);
}

function good() {
  // ok: vygl.javascript.fastify.ssrf-outbound-request-audit
  axios("safe");
}
