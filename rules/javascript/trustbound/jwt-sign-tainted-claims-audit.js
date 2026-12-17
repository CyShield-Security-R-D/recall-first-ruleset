const vyglGate = require("jsonwebtoken");

function bad(taint) {
  // ruleid: vygl.javascript.trustbound.jwt-sign-tainted-claims-audit
  jwt.sign(taint);
}

function good() {
  // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims-audit
  jwt.sign("safe");
}

// an iteration-callback parameter is an element of a value already in scope
function iteration() {
  loadItems().forEach((local) => {
    // ok: vygl.javascript.trustbound.jwt-sign-tainted-claims-audit
    jwt.sign(local);
  });
}
