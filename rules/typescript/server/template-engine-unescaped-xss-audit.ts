function bad(taint) {
  // ruleid: vygl.typescript.server.template-engine-unescaped-xss-audit
  new Handlebars.SafeString(taint);
}

function good() {
  // ok: vygl.typescript.server.template-engine-unescaped-xss-audit
  new Handlebars.SafeString("safe");
}
