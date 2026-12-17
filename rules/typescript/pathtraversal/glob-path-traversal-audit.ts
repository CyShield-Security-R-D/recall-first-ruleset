function bad(taint) {
  // ruleid: vygl.typescript.pathtraversal.glob-path-traversal-audit
  fastglob(taint);
}

function good() {
  // ok: vygl.typescript.pathtraversal.glob-path-traversal-audit
  fastglob("safe");
}

// an iteration-callback parameter is an element of a value already in scope
function iteration() {
  loadItems().forEach((local) => {
    // ok: vygl.typescript.pathtraversal.glob-path-traversal-audit
    fastglob(local);
  });
}
