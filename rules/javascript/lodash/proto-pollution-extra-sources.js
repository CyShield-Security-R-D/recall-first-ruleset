const _ = require("lodash");
const qs = require("qs");
const express = require("express");
const app = express();

app.get("/prefs", (req, res) => {
  const prefs = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, req.cookies);
  res.json(prefs);
});

app.get("/hdr", (req, res) => {
  const ctx = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.defaultsDeep(ctx, req.headers);
  res.json(ctx);
});

app.get("/raw", (req, res) => {
  const parsed = qs.parse(req.url.split("?")[1]);
  const out = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(out, parsed);
  res.json(out);
});

function buildSafePrefs() {
  const prefs = {};
  // ok: vygl.javascript.lodash.proto-pollution-extra-sources
  _.merge(prefs, { theme: "dark", locale: "en-US" });
  return prefs;
}

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { headers: { "x-theme": "dark" } };
// ok: vygl.javascript.lodash.proto-pollution-extra-sources
const bootstrap = _.merge({}, staticCfg.headers);
