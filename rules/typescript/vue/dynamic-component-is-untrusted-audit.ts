function bad(taint) {
  // ruleid: vygl.typescript.vue.dynamic-component-is-untrusted-audit
  resolveComponent(taint);
}

function good() {
  // ok: vygl.typescript.vue.dynamic-component-is-untrusted-audit
  resolveComponent("safe");
}
