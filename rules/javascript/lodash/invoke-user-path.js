const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/call", (req, res) => {
  const target = buildService();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const result = _.invoke(target, req.body.method, req.body.args);
  res.json({ result });
});

app.get("/batch", (req, res) => {
  const items = loadItems();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const out = _.invokeMap(items, req.query.fn);
  res.json(out);
});

const { invoke } = require("lodash");
app.post("/call2", (req, res) => {
  const target = buildService();
  // ruleid: vygl.javascript.lodash.invoke-user-path
  const result = invoke(target, req.params.action);
  res.json({ result });
});

app.post("/call-safe", (req, res) => {
  const target = buildService();
  // ok: vygl.javascript.lodash.invoke-user-path
  const result = _.invoke(target, "refresh");
  res.json({ result });
});

function buildService() {
  return { reset() {}, refresh() {} };
}
function loadItems() {
  return [];
}

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { method: "refresh" } };
// ok: vygl.javascript.lodash.invoke-user-path
const bootstrap = _.invoke(buildService(), staticCfg.body.method);
