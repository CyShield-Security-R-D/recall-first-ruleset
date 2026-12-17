const mongoose = require("mongoose");

// ruleid: vygl.javascript.mongoose.connection-tls-disabled
mongoose.connect(process.env.MONGODB_URI, { tlsAllowInvalidCertificates: true });

// ruleid: vygl.javascript.mongoose.connection-tls-disabled
mongoose.connect(process.env.MONGODB_URI, { tls: true, tlsInsecure: true });

// ruleid: vygl.javascript.mongoose.connection-tls-disabled
mongoose.createConnection(process.env.MONGODB_URI, { ssl: true, sslValidate: false });

// ok: vygl.javascript.mongoose.connection-tls-disabled
mongoose.connect(process.env.MONGODB_URI, { tls: true, tlsCAFile: "/etc/ssl/rds-ca.pem" });
