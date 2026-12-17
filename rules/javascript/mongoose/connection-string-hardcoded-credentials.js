const mongoose = require("mongoose");

// ruleid: vygl.javascript.mongoose.connection-string-hardcoded-credentials
mongoose.connect("mongodb://appuser:S3cr3tP@ss@db.internal:27017/prod");

// ruleid: vygl.javascript.mongoose.connection-string-hardcoded-credentials
mongoose.createConnection("mongodb+srv://admin:hunter2@cluster0.mongodb.net/app");

// ok: vygl.javascript.mongoose.connection-string-hardcoded-credentials
mongoose.connect(process.env.MONGODB_URI);

// ok: vygl.javascript.mongoose.connection-string-hardcoded-credentials
mongoose.connect("mongodb://localhost:27017/devdb");
