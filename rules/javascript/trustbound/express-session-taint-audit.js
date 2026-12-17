const vyglGate = require("express");

function bad(taint) {
  // ruleid: vygl.javascript.trustbound.express-session-taint-audit
  Object.assign(taint.session);
}

function good() {
  // ok: vygl.javascript.trustbound.express-session-taint-audit
  Object.assign("safe".session);
}

// an iteration-callback parameter is an element of a value already in scope
function iteration() {
  loadItems().forEach((local) => {
    // ok: vygl.javascript.trustbound.express-session-taint-audit
    Object.assign(local.session);
  });
}
