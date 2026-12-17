const fs = require("fs");
const { Sequelize } = require("sequelize");

const insecure = new Sequelize("postgres://db.internal/app", {
  dialect: "postgres",
  dialectOptions: {
    ssl: {
      require: true,
      // ruleid: vygl.javascript.sequelize.ssl-reject-unauthorized-false
      rejectUnauthorized: false,
    },
  },
});

// ok: vygl.javascript.sequelize.ssl-reject-unauthorized-false
const secure = new Sequelize("postgres://db.internal/app", {
  dialect: "postgres",
  dialectOptions: {
    ssl: {
      require: true,
      rejectUnauthorized: true,
      ca: fs.readFileSync("/etc/ssl/rds-ca.pem").toString(),
    },
  },
});

module.exports = { insecure, secure };
