function bad(taint) {
  // ruleid: vygl.javascript.fastify.sendfile-path-traversal-audit
  reply.sendFile(taint);
}

function good() {
  // ok: vygl.javascript.fastify.sendfile-path-traversal-audit
  reply.sendFile("safe");
}
