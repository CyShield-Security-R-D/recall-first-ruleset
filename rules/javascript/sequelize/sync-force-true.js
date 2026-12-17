const { Sequelize } = require("sequelize");
const sequelize = new Sequelize("postgres://localhost/app");
const User = require("./models/user");

async function resetSchema() {
  // ruleid: vygl.javascript.sequelize.sync-force-true
  await sequelize.sync({ force: true });
}

async function resetUserTable() {
  // ruleid: vygl.javascript.sequelize.sync-force-true
  await User.sync({ force: true });
}

async function safeSync() {
  // ok: vygl.javascript.sequelize.sync-force-true
  await sequelize.sync();
}

async function safeAlter() {
  // ok: vygl.javascript.sequelize.sync-force-true
  await sequelize.sync({ alter: true });
}
