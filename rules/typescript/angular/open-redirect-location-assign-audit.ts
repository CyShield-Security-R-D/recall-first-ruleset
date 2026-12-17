function bad(taint) {
  // ruleid: vygl.typescript.angular.open-redirect-location-assign-audit
  window.location.assign(taint);
}

function good() {
  // ok: vygl.typescript.angular.open-redirect-location-assign-audit
  window.location.assign("safe");
}
