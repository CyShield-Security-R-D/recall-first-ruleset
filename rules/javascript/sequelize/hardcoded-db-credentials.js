const { Sequelize } = require("sequelize");

// ruleid: vygl.javascript.sequelize.hardcoded-db-credentials
const s1 = new Sequelize("app_db", "app_user", "S3cr3tP@ss", {
  host: "localhost",
  dialect: "postgres",
});

// ruleid: vygl.javascript.sequelize.hardcoded-db-credentials
const s2 = new Sequelize("postgres://app_user:S3cr3tP@ss@db.internal:5432/app");

// ok: vygl.javascript.sequelize.hardcoded-db-credentials
const s3 = new Sequelize("app_db", "app_user", process.env.DB_PASSWORD, {
  host: "localhost",
  dialect: "postgres",
});

// ok: vygl.javascript.sequelize.hardcoded-db-credentials
const s4 = new Sequelize(process.env.DATABASE_URL);

module.exports = { s1, s2, s3, s4 };
