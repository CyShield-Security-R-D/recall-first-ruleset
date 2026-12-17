const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/set", (req, res) => {
  const obj = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, req.body.path, req.body.value);
  res.json(obj);
});

app.post("/setwith", (req, res) => {
  const obj = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.setWith(obj, req.query.key, "x", Object);
  res.json(obj);
});

app.put("/update", (req, res) => {
  const state = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  _.update(state, req.params.field, () => Date.now());
  res.json(state);
});

const { set } = require("lodash");
app.post("/set2", (req, res) => {
  const doc = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-set
  set(doc, req.body.pointer, req.body.data);
  res.json(doc);
});

app.post("/set-safe", (req, res) => {
  const obj = {};
  // ok: vygl.javascript.lodash.proto-pollution-set
  _.set(obj, "user.profile.name", req.body.value);
  res.json(obj);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { path: "user.profile.name" } };
// ok: vygl.javascript.lodash.proto-pollution-set
const bootstrap = _.set({}, staticCfg.body.path, 1);
