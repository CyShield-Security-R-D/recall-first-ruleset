function bad(taint) {
  // ruleid: vygl.javascript.fastify.prototype-pollution-audit
  Object.assign(taint, src);
}

function good() {
  // ok: vygl.javascript.fastify.prototype-pollution-audit
  Object.assign("safe", src);
}
