const serialize = require("node-serialize");
const express = require("express");
const app = express();

app.use(express.json());

app.post("/session", (req, res) => {
  const blob = req.body.session;

  // ruleid: vygl.javascript.node-stdlib.node-serialize-rce
  const obj = serialize.unserialize(blob);
  res.json(obj);
});

app.get("/restore", (req, res) => {
  const { unserialize } = serialize;

  // ruleid: vygl.javascript.node-stdlib.node-serialize-rce
  const state = unserialize(req.query.state);
  res.json(state);
});

app.post("/json-session", (req, res) => {
  // ok: vygl.javascript.node-stdlib.node-serialize-rce
  const obj = JSON.parse(req.body.session);
  res.json(obj);
});

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.node-serialize-rce
const cfgObj = serialize.unserialize(settings.body.session);

module.exports = app;
