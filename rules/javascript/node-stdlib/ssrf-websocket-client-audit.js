function bad(taint) {
  // ruleid: vygl.javascript.node-stdlib.ssrf-websocket-client-audit
  new WebSocket(taint);
}

function good() {
  // ok: vygl.javascript.node-stdlib.ssrf-websocket-client-audit
  new WebSocket("safe");
}
