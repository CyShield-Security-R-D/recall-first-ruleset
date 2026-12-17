function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.ssrf-http-proxy-audit
  proxy.web(taint, res, {target: url});
}

function good() {
  // ok: vygl.javascript.node-stdlib.ssrf-http-proxy-audit
  proxy.web("safe", res, {target: url});
}
