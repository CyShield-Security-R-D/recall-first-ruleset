const mongoose = require("mongoose");

// ruleid: vygl.javascript.mongoose.sanitize-filter-disabled
mongoose.set("sanitizeFilter", false);

// ruleid: vygl.javascript.mongoose.sanitize-filter-disabled
mongoose.set("strictQuery", false);

const User = mongoose.model("User", new mongoose.Schema({ name: String }));

async function run(req) {
  // ruleid: vygl.javascript.mongoose.sanitize-filter-disabled
  return User.find({ name: req.query.name }, null, { sanitizeFilter: false });
}

// ok: vygl.javascript.mongoose.sanitize-filter-disabled
mongoose.set("sanitizeFilter", true);

async function runSafe(req) {
  // ok: vygl.javascript.mongoose.sanitize-filter-disabled
  return User.find({ name: String(req.query.name) });
}

module.exports = { run, runSafe };
