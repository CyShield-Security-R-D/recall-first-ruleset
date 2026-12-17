function bad(taint) {
  // ruleid: vygl.typescript.angular.insert-adjacent-html-untrusted-audit
  el.insertAdjacentHTML(taint, x);
}

function good() {
  // ok: vygl.typescript.angular.insert-adjacent-html-untrusted-audit
  el.insertAdjacentHTML("safe", x);
}
