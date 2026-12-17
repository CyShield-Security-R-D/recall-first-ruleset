const { Sequelize } = require('sequelize');
const nodemailer = require('nodemailer');

// ruleid: vygl.javascript.sequelize.enforce-tls
const ledgerDb = new Sequelize('ledger', 'ledger_app', process.env.LEDGER_DB_PASS, {
  host: 'ledger-db.internal',
  dialect: 'postgres',
  pool: { max: 10 },
});

const crmDb = new Sequelize(process.env.CRM_DATABASE_URL, {
  dialect: 'mysql',
  dialectOptions: {
    connectTimeout: 5000,
    // ruleid: vygl.javascript.sequelize.enforce-tls
    ssl: false,
  },
});

module.exports.staging = {
  // ruleid: vygl.javascript.sequelize.enforce-tls
  staging: { username: 'svc', database: 'orders', host: 'orders-db.staging', dialect: 'mariadb' },
};

// ok: vygl.javascript.sequelize.enforce-tls
const analyticsDb = new Sequelize('analytics', 'reader', process.env.ANALYTICS_DB_PASS, {
  host: 'analytics-db.internal',
  dialect: 'postgres',
  dialectOptions: {
    ssl: { require: true, rejectUnauthorized: true },
  },
});

// ok: vygl.javascript.sequelize.enforce-tls
const scratchDb = new Sequelize({ dialect: 'sqlite', storage: './tmp/scratch.sqlite' });

const mailer = nodemailer.createTransport({
  host: 'smtp.internal',
  port: 25,
  // todook: vygl.javascript.sequelize.enforce-tls
  ssl: false,
});
