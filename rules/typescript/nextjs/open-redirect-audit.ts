function bad(taint) {
  // ruleid: vygl.typescript.nextjs.open-redirect-audit
  redirect(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.open-redirect-audit
  redirect("safe");
}
