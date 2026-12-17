const mongoose = require("mongoose");
const Schema = mongoose.Schema;

// ruleid: vygl.javascript.mongoose.schema-mixed-type
const settingsSchema = new mongoose.Schema({
  owner: String,
  config: mongoose.Schema.Types.Mixed,
});

// ruleid: vygl.javascript.mongoose.schema-mixed-type
const metaSchema = new mongoose.Schema({
  meta: { type: Schema.Types.Mixed, default: {} },
});

// ok: vygl.javascript.mongoose.schema-mixed-type
const userSchema = new mongoose.Schema({
  name: String,
  age: Number,
  prefs: new mongoose.Schema({ theme: String, locale: String }),
});

module.exports = { settingsSchema, metaSchema, userSchema };
