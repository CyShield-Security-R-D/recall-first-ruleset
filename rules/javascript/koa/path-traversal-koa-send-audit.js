function bad(taint) {
  // ruleid: vygl.javascript.koa.path-traversal-koa-send-audit
  send(taint);
}

function good() {
  // ok: vygl.javascript.koa.path-traversal-koa-send-audit
  send("safe");
}
