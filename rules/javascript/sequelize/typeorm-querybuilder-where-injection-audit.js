const vyglGate = require("typeorm");

function bad(taint) {
  // ruleid: vygl.javascript.sequelize.typeorm-querybuilder-where-injection-audit
  qb.where(taint);
}

function good() {
  // ok: vygl.javascript.sequelize.typeorm-querybuilder-where-injection-audit
  qb.where("safe");
}

// an iteration-callback parameter is an element of a value already in scope
function iteration() {
  loadItems().forEach((local) => {
    // ok: vygl.javascript.sequelize.typeorm-querybuilder-where-injection-audit
    qb.where(local);
  });
}
