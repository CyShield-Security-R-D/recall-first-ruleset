const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/profile", (req, res) => {
  const target = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, req.body);
  res.json(target);
});

app.post("/settings", (req, res) => {
  const config = loadDefaults();
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.mergeWith(config, req.query, customizer);
  res.json(config);
});

app.post("/import", (req, res) => {
  const parsed = JSON.parse(req.rawBody);
  const out = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  _.merge(out, parsed);
  res.json(out);
});

// Destructured import style.
const { merge } = require("lodash");
app.post("/merge2", (req, res) => {
  const dst = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-merge
  merge(dst, req.body.preferences);
  res.json(dst);
});

app.post("/safe", (req, res) => {
  const target = {};
  const clean = { theme: String(req.body.theme), lang: String(req.body.lang) };
  // ok: vygl.javascript.lodash.proto-pollution-merge
  _.merge(target, clean);
  res.json(target);
});

function loadDefaults() {
  return { theme: "light" };
}
function customizer(a, b) {
  return b;
}

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { theme: "dark" } };
// ok: vygl.javascript.lodash.proto-pollution-merge
const bootstrap = _.merge({}, staticCfg.body);
