function bad(taint) {
  // ruleid: vygl.javascript.graphql.resolver-ssrf-audit
  axios(taint);
}

function good() {
  // ok: vygl.javascript.graphql.resolver-ssrf-audit
  axios("safe");
}
