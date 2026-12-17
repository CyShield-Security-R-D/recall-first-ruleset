const User = require("./models/user");

async function createUnvalidated(data) {
  // ruleid: vygl.javascript.sequelize.validation-disabled
  return User.create(data, { validate: false });
}

async function saveUnvalidated(instance) {
  // ruleid: vygl.javascript.sequelize.validation-disabled
  return instance.save({ validate: false });
}

async function bulkUnvalidated(rows) {
  // ruleid: vygl.javascript.sequelize.validation-disabled
  return User.bulkCreate(rows, { validate: false });
}

async function createValidated(data) {
  // ok: vygl.javascript.sequelize.validation-disabled
  return User.create(data);
}

async function bulkValidated(rows) {
  // ok: vygl.javascript.sequelize.validation-disabled
  return User.bulkCreate(rows, { validate: true });
}
