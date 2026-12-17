const _ = require("lodash");

function pollute1(target) {
  // ruleid: vygl.javascript.lodash.proto-key-literal-merge
  _.merge(target, { "__proto__": { isAdmin: true } });
}

function pollute2(target) {
  // ruleid: vygl.javascript.lodash.proto-key-literal-merge
  _.defaultsDeep(target, { "__proto__": { polluted: 1 } });
}

function pollute3(obj) {
  // ruleid: vygl.javascript.lodash.proto-key-literal-merge
  _.set(obj, "__proto__.polluted", true);
}

function pollute4(obj) {
  // ruleid: vygl.javascript.lodash.proto-key-literal-merge
  _.set(obj, "constructor.prototype.polluted", true);
}

function pollute5(obj) {
  // ruleid: vygl.javascript.lodash.proto-key-literal-merge
  _.setWith(obj, "a.__proto__.x", 1, Object);
}

function safeMerge(target) {
  // ok: vygl.javascript.lodash.proto-key-literal-merge
  _.merge(target, { theme: "dark", lang: "en" });
}

function safeSet(obj) {
  // ok: vygl.javascript.lodash.proto-key-literal-merge
  _.set(obj, "user.profile.name", "alice");
}
