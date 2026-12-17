const _ = require("lodash");
const express = require("express");
const app = express();

app.post("/render", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(req.body.template);
  res.send(compiled({ name: "world" }));
});

app.get("/preview", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(req.query.tpl, { variable: "data" });
  res.send(compiled({}));
});

app.post("/email", (req, res) => {
  const body = req.body.subjectTemplate;
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = _.template(body);
  res.send(compiled(req.body.vars));
});

const { template } = require("lodash");
app.post("/render2", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-injection
  const compiled = template(req.body.tpl);
  res.send(compiled({}));
});

const GREETING = "Hello, <%= user.name %>!";
app.post("/safe", (req, res) => {
  // ok: vygl.javascript.lodash.template-injection
  const compiled = _.template(GREETING);
  res.send(compiled({ user: { name: String(req.body.name) } }));
});

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { body: { template: "<%= x %>" } };
// ok: vygl.javascript.lodash.template-injection
const bootstrap = _.template(staticCfg.body.template);
