const vyglGate = require("koa");

function bad(taint) {
  // ruleid: vygl.javascript.koa.eval-on-request-audit
  vm.runInNewContext(taint);
}

function good() {
  // ok: vygl.javascript.koa.eval-on-request-audit
  vm.runInNewContext("safe");
}

// an iteration-callback parameter is an element of a value already in scope
function iteration() {
  loadItems().forEach((local) => {
    // ok: vygl.javascript.koa.eval-on-request-audit
    vm.runInNewContext(local);
  });
}
