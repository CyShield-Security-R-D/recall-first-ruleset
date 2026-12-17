const vyglGate = require("next/server");

function bad(taint) {
  // ruleid: vygl.typescript.nextjs.gssp-context-injection-audit
  axios.get(taint);
}

function good() {
  // ok: vygl.typescript.nextjs.gssp-context-injection-audit
  axios.get("safe");
}

// an iteration-callback parameter is an element of a value already in scope
function iteration() {
  loadItems().forEach((local) => {
    // ok: vygl.typescript.nextjs.gssp-context-injection-audit
    axios.get(local);
  });
}
