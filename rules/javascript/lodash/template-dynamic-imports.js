const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/render", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= greet() %>", { imports: req.body.imports });
  res.send(compiled({}));
});

app.get("/v", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= data.x %>", { variable: req.query.varName });
  res.send(compiled({ x: 1 }));
});

const { template } = require("lodash");
app.post("/src", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-dynamic-imports
  const compiled = template("<%= x %>", { sourceURL: req.body.src });
  res.send(compiled({ x: 1 }));
});

app.post("/safe", (req, res) => {
  // ok: vygl.javascript.lodash.template-dynamic-imports
  const compiled = _.template("<%= data.name %>", { variable: "data" });
  res.send(compiled({ name: String(req.body.name) }));
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { imports: {} } };
// ok: vygl.javascript.lodash.template-dynamic-imports
const bootstrap = _.template("<%= greet() %>", { imports: staticCfg.body.imports });
