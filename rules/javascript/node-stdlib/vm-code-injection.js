const vm = require("vm");
const express = require("express");
const app = express();

app.post("/eval", (req, res) => {
  const expr = req.body.expression;

  // ruleid: vygl.javascript.node-stdlib.vm-code-injection
  const result = vm.runInNewContext(expr, { Math });
  res.json({ result });
});

app.post("/run", (req, res) => {
  const code = req.body.code;

  // ruleid: vygl.javascript.node-stdlib.vm-code-injection
  const script = new vm.Script(code);
  res.end(String(script.runInThisContext()));
});

app.get("/calc", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.vm-code-injection
  res.json({ value: eval(req.query.formula) });
});

app.post("/parse", (req, res) => {
  // ok: vygl.javascript.node-stdlib.vm-code-injection
  const data = JSON.parse(req.body.payload);
  res.json(data);
});

app.get("/static-eval", (req, res) => {
  // ok: vygl.javascript.node-stdlib.vm-code-injection
  const result = vm.runInNewContext("1 + 1");
  res.json({ result });
});

app.get("/safe-numeric", (req, res) => {
  // ok: vygl.javascript.node-stdlib.vm-code-injection
  const result = vm.runInNewContext("1 + " + Number(req.query.n));
  res.json({ result });
});

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.vm-code-injection
const cfgResult = vm.runInNewContext(settings.body.expression, { Math });

module.exports = app;

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.vm-code-injection
    res.json({ value: eval(record.query.formula) });
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const expr = event.body.expression;

  // ruleid: vygl.javascript.node-stdlib.vm-code-injection
  const result = vm.runInNewContext(expr, { Math });
  context.json({ result });
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  const expr = event.body.expression;

  // ok: vygl.javascript.node-stdlib.vm-code-injection
  const result = vm.runInNewContext(expr, { Math });
  context.json({ result });
  });
}
