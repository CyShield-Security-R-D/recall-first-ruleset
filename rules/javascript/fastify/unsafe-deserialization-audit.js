function bad(taint) {
  // ruleid: vygl.javascript.fastify.unsafe-deserialization-audit
  ser.unserialize(taint);
}

function good() {
  // ok: vygl.javascript.fastify.unsafe-deserialization-audit
  ser.unserialize("safe");
}
