function bad(taint) {
  // ruleid: vygl.typescript.vue.open-redirect-untrusted-audit
  location.assign(taint);
}

function good() {
  // ok: vygl.typescript.vue.open-redirect-untrusted-audit
  location.assign("safe");
}
