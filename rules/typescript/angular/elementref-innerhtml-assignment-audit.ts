function bad(taint) {
  // ruleid: vygl.typescript.angular.elementref-innerhtml-assignment-audit
  ref.nativeElement.insertAdjacentHTML(taint);
}

function good() {
  // ok: vygl.typescript.angular.elementref-innerhtml-assignment-audit
  ref.nativeElement.insertAdjacentHTML("safe");
}
