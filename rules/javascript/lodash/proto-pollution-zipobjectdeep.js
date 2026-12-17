const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/zip", (req, res) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(req.body.paths, req.body.values);
  res.json(out);
});

app.post("/zip-query", (req, res) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(req.query.keys, ["v"]);
  res.json(out);
});

const { zipObjectDeep } = require("lodash");
app.post("/zip2", (req, res) => {
  // ruleid: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = zipObjectDeep(req.body.fields, req.body.vals);
  res.json(out);
});

app.post("/zip-safe", (req, res) => {
  const fixed = ["user.name", "user.email"];
  // ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep
  const out = _.zipObjectDeep(fixed, [req.body.name, req.body.email]);
  res.json(out);
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { paths: ["user.name"] } };
// ok: vygl.javascript.lodash.proto-pollution-zipobjectdeep
const bootstrap = _.zipObjectDeep(staticCfg.body.paths, ["v"]);
