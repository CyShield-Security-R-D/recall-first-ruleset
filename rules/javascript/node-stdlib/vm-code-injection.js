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
