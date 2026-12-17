import { Sequelize } from 'sequelize';
import { Agent } from 'node:https';

const billingTls = {
  application_name: 'billing-api',
  ssl: {
    rejectUnauthorized: true,
    // ruleid: vygl.javascript.sequelize.ssl-weak-tls-min-version
    minVersion: 'TLSv1',
  },
};
const billingDb = new Sequelize(process.env.BILLING_DB_URL, { dialect: 'postgres', dialectOptions: billingTls });

const archiveDb = new Sequelize('archive', 'archivist', process.env.ARCHIVE_DB_PASS, {
  host: 'archive-db.internal',
  dialect: 'mysql',
  // ruleid: vygl.javascript.sequelize.ssl-weak-tls-min-version
  dialectOptions: { ssl: { minVersion: "TLSv1.1", ca: loadCa() } },
});

const reportingTls = {
  ssl: {
    ca: loadCa(),
    // ok: vygl.javascript.sequelize.ssl-weak-tls-min-version
    minVersion: 'TLSv1.2',
  },
};
const reportingDb = new Sequelize(process.env.REPORTING_DB_URL, { dialect: 'postgres', dialectOptions: reportingTls });

const searchDb = new Sequelize(process.env.SEARCH_DB_URL, {
  dialect: 'mariadb',
  // ok: vygl.javascript.sequelize.ssl-weak-tls-min-version
  dialectOptions: { ssl: { minVersion: 'TLSv1.3', rejectUnauthorized: true } },
});

// ok: vygl.javascript.sequelize.ssl-weak-tls-min-version
const legacyAgent = new Agent({ keepAlive: true, minVersion: 'TLSv1' });

export { billingDb, archiveDb, reportingDb, searchDb, legacyAgent };
