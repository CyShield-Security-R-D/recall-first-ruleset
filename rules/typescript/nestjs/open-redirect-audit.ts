function bad(taint) {
  // ruleid: vygl.typescript.nestjs.open-redirect-audit
  res.redirect(taint);
}

function good() {
  // ok: vygl.typescript.nestjs.open-redirect-audit
  res.redirect("safe");
}
