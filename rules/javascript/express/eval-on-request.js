const express = require("express");
const app = express();
app.use(express.json());

app.post("/calc", (req, res) => {
  // ruleid: vygl.javascript.express.eval-on-request
  const result = eval(req.body.expr);
  res.json({ result });
});

app.post("/fn", (req, res) => {
  // ruleid: vygl.javascript.express.eval-on-request
  const f = new Function("x", req.body.code);
  res.json({ out: f(1) });
});

app.post("/safe", (req, res) => {
  // ok: vygl.javascript.express.eval-on-request
  const data = JSON.parse(req.body.payload);
  res.json(data);
});

app.post("/safe-num", (req, res) => {
  // ok: vygl.javascript.express.eval-on-request
  const result = eval("1 + " + Number(req.body.n));
  res.json({ result });
});

// source-shaped access on a NON-request object, outside any handler:
// the old unanchored rule flagged this; the handler-anchored rule must not.
const cfg = loadConfig();
// ok: vygl.javascript.express.eval-on-request
eval(cfg.body.expr);
