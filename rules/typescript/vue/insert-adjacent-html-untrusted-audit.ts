function bad(taint) {
  // ruleid: vygl.typescript.vue.insert-adjacent-html-untrusted-audit
  el.insertAdjacentHTML(taint, x);
}

function good() {
  // ok: vygl.typescript.vue.insert-adjacent-html-untrusted-audit
  el.insertAdjacentHTML("safe", x);
}
