const vyglGate = require("typeorm");

function bad(taint) {
  // ruleid: vygl.typescript.typeorm.querybuilder-where-injection-audit
  qb.andHaving(taint);
}

function good() {
  // ok: vygl.typescript.typeorm.querybuilder-where-injection-audit
  qb.andHaving("safe");
}

// an iteration-callback parameter is an element of a value already in scope
function iteration() {
  loadItems().forEach((local) => {
    // ok: vygl.typescript.typeorm.querybuilder-where-injection-audit
    qb.andHaving(local);
  });
}
