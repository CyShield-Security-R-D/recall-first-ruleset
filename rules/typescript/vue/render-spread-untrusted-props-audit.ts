function bad(taint) {
  // ruleid: vygl.typescript.vue.render-spread-untrusted-props-audit
  h(taint, props);
}

function good() {
  // ok: vygl.typescript.vue.render-spread-untrusted-props-audit
  h("safe", props);
}
