const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/options", (req, res) => {
  const opts = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, req.body);
  res.json(opts);
});

app.post("/config", (req, res) => {
  const cfg = { retries: 3 };
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaults(cfg, req.query);
  res.json(cfg);
});

app.post("/import", (req, res) => {
  const parsed = JSON.parse(req.rawBody);
  const dst = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(dst, parsed);
  res.json(dst);
});

const { defaultsDeep } = require("lodash");
app.post("/d2", (req, res) => {
  const dst = {};
  // ruleid: vygl.javascript.lodash.proto-pollution-defaultsdeep
  defaultsDeep(dst, req.body.opts);
  res.json(dst);
});

app.post("/safe", (req, res) => {
  const opts = {};
  const clean = { retries: Number(req.body.retries) };
  // ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
  _.defaultsDeep(opts, clean);
  res.json(opts);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { retries: 3 } };
// ok: vygl.javascript.lodash.proto-pollution-defaultsdeep
const bootstrap = _.defaultsDeep({}, staticCfg.body);
