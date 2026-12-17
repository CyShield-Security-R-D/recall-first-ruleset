const _ = require("lodash");

function cloneOptions(source) {
  // ruleid: vygl.javascript.lodash.proto-pollution-merge-empty-target
  return _.merge({}, source);
}

function withDefaults(userOpts) {
  // ruleid: vygl.javascript.lodash.proto-pollution-merge-empty-target
  return _.defaultsDeep({}, userOpts);
}

function mergeCustom(incoming) {
  // ruleid: vygl.javascript.lodash.proto-pollution-merge-empty-target
  return _.mergeWith({}, incoming, (a, b) => b);
}

const { merge } = require("lodash");
function absorb(data) {
  // ruleid: vygl.javascript.lodash.proto-pollution-merge-empty-target
  return merge({}, data);
}

function safeLiteral() {
  // ok: vygl.javascript.lodash.proto-pollution-merge-empty-target
  return _.merge({}, { theme: "dark", retries: 3 });
}

// --- precision audit ---
function notLodash(state, patch) {
  // `merge` on a store / Immutable collection is not lodash
  // ok: vygl.javascript.lodash.proto-pollution-merge-empty-target
  return state.merge({}, patch);
}

// --- review pass 2: lodash reached through the global object ---
function cloneGlobal(source) {
  // ruleid: vygl.javascript.lodash.proto-pollution-merge-empty-target
  return window._.merge({}, source);
}
