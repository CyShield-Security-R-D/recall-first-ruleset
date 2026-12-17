function bad(taint) {
  // ruleid: vygl.typescript.nestjs.undici-raw-socket-ssrf-audit
  undici.request(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.undici-raw-socket-ssrf-audit
  undici.request("safe");
}
