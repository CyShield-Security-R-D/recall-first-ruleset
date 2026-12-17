function bad(taint) {
  // ruleid: vygl.typescript.vue.runtime-template-compile-untrusted-audit
  Vue.compile(taint);
}

function good() {
  // ok: vygl.typescript.vue.runtime-template-compile-untrusted-audit
  Vue.compile("safe");
}
