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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.node-serialize-rce
    const state = unserialize(record.query.state);
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const blob = event.body.session;

  // ruleid: vygl.javascript.node-stdlib.node-serialize-rce
  const obj = serialize.unserialize(blob);
  context.json(obj);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  const blob = event.body.session;

  // ok: vygl.javascript.node-stdlib.node-serialize-rce
  const obj = serialize.unserialize(blob);
  context.json(obj);
  });
}
