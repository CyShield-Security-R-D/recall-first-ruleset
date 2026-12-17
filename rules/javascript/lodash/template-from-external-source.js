const _ = require("lodash");
const fs = require("fs");
const express = require("express");
const app = express();

app.get("/themed", (req, res) => {
  const tpl = req.cookies.layout;
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(tpl);
  res.send(compiled({}));
});

app.get("/hdr", (req, res) => {
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(req.headers["x-template"]);
  res.send(compiled({}));
});

function renderStored(path) {
  const raw = fs.readFileSync(path, "utf8");
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(raw);
  return compiled({});
}

function renderEnv() {
  const tpl = process.env.BANNER_TEMPLATE;
  // ruleid: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(tpl);
  return compiled({});
}

const SAFE_TPL = "<p>Welcome <%= name %></p>";
function renderSafe(name) {
  // ok: vygl.javascript.lodash.template-from-external-source
  const compiled = _.template(SAFE_TPL);
  return compiled({ name: String(name) });
}

// A config object with request-shaped keys, used at module top level (no handler).
const staticCfg = { headers: { xtpl: "<p><%= x %></p>" } };
// ok: vygl.javascript.lodash.template-from-external-source
const bootstrap = _.template(staticCfg.headers.xtpl);
