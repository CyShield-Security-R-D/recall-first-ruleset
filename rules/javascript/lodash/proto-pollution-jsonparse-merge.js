const _ = require("lodash");
const fs = require("fs");

function loadConfig(raw) {
  const parsed = JSON.parse(raw);
  const cfg = { debug: false };
  // ruleid: vygl.javascript.lodash.proto-pollution-jsonparse-merge
  _.merge(cfg, parsed);
  return cfg;
}

function fromFile(path) {
  const data = JSON.parse(fs.readFileSync(path, "utf8"));
  const out = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-jsonparse-merge
  _.defaultsDeep(out, data);
  return out;
}

function onMessage(msg) {
  const payload = JSON.parse(msg);
  const state = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-jsonparse-merge
  _.mergeWith(state, payload, (a, b) => b);
  return state;
}

const { merge } = require("lodash");
function applyPatch(raw) {
  const patch = JSON.parse(raw);
  const doc = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-jsonparse-merge
  merge(doc, patch);
  return doc;
}

function safeLoad(raw) {
  const parsed = JSON.parse(raw);
  const cfg = {};
  // ok: vygl.javascript.lodash.proto-pollution-jsonparse-merge
  _.merge(cfg, { debug: Boolean(parsed.debug), level: Number(parsed.level) });
  return cfg;
}

// --- precision audit ---
function mergeInto(raw) {
  // the parsed JSON is only the merge TARGET; `store.merge` is not lodash
  // ok: vygl.javascript.lodash.proto-pollution-jsonparse-merge
  const a = _.merge(JSON.parse(raw), DEFAULTS);
  // ok: vygl.javascript.lodash.proto-pollution-jsonparse-merge
  const b = store.merge(DEFAULTS, JSON.parse(raw));
  return [a, b];
}

// --- review pass 2: lodash reached through the global object ---
function loadGlobal(raw) {
  const cfg = {};
  const parsed = JSON.parse(raw);
  // ruleid: vygl.javascript.lodash.proto-pollution-jsonparse-merge
  window._.merge(cfg, parsed);
  return cfg;
}
