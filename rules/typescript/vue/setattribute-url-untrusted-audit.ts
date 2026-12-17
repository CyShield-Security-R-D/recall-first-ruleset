function bad(taint) {
  // ruleid: vygl.typescript.vue.setattribute-url-untrusted-audit
  el.setAttribute(taint, x);
}

function good() {
  // ok: vygl.typescript.vue.setattribute-url-untrusted-audit
  el.setAttribute("safe", x);
}
