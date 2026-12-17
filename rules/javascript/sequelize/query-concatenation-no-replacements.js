const { Sequelize, QueryTypes } = require("sequelize");
const sequelize = new Sequelize("postgres://localhost/app");

async function byId(id) {
  // ruleid: vygl.javascript.sequelize.query-concatenation-no-replacements
  return sequelize.query("SELECT * FROM users WHERE id = " + id);
}

async function byName(name) {
  // ruleid: vygl.javascript.sequelize.query-concatenation-no-replacements
  return sequelize.query(`SELECT * FROM users WHERE name = '${name}'`, {
    type: QueryTypes.SELECT,
  });
}

async function safeReplacements(id) {
  // ok: vygl.javascript.sequelize.query-concatenation-no-replacements
  return sequelize.query("SELECT * FROM users WHERE id = :id", {
    replacements: { id },
    type: QueryTypes.SELECT,
  });
}

async function safeBind(name) {
  // ok: vygl.javascript.sequelize.query-concatenation-no-replacements
  return sequelize.query(`SELECT * FROM users WHERE name = $1`, {
    bind: [name],
    type: QueryTypes.SELECT,
  });
}
