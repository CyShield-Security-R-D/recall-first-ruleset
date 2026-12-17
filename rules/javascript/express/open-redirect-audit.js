function bad(taint) {
  // ruleid: vygl.javascript.express.open-redirect-audit
  res.redirect(taint);
}

function good() {
  // ok: vygl.javascript.express.open-redirect-audit
  res.redirect("safe");
}
