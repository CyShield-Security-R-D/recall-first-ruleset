function bad(taint) {
  // ruleid: vygl.javascript.fastify.open-redirect-audit
  reply.redirect(taint);
}

function good() {
  // ok: vygl.javascript.fastify.open-redirect-audit
  reply.redirect("safe");
}
