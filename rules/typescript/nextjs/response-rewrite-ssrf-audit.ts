function bad(taint) {
  // ruleid: vygl.typescript.nextjs.response-rewrite-ssrf-audit
  NextResponse.rewrite(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.response-rewrite-ssrf-audit
  NextResponse.rewrite("safe");
}
