function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.ssrf-net-connect-audit
  net.connect(taint, host);
}

function good() {
  // ok: vygl.javascript.node-stdlib.ssrf-net-connect-audit
  net.connect("safe", host);
}
