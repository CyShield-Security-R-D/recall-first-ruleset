function bad(taint) {
  // ruleid: vygl.javascript.express.render-view-traversal-audit
  res.render(taint);
}

function good() {
  // ok: vygl.javascript.express.render-view-traversal-audit
  res.render("safe");
}
