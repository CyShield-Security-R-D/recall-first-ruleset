const httpProxy = require("http-proxy");
const { createProxyMiddleware } = require("http-proxy-middleware");
const express = require("express");
const app = express();

// http-proxy: proxy.web with user-controlled target
const proxy = httpProxy.createProxy();
app.all("/proxy-to/:target", (req, res) => {
  const target = req.params.target;
  // ruleid: vygl.javascript.node-stdlib.ssrf-http-proxy
  proxy.web(req, res, { target: target });
});

// http-proxy-middleware: dynamic createProxyMiddleware
app.use("/api", (req, res, next) => {
  const backend = req.query.backend;
  // ruleid: vygl.javascript.node-stdlib.ssrf-http-proxy
  createProxyMiddleware({ target: backend, changeOrigin: true })(req, res, next);
});

// http-proxy: createProxyServer with user target
app.get("/custom-proxy", (req, res) => {
  const target = req.body.endpoint;
  // ruleid: vygl.javascript.node-stdlib.ssrf-http-proxy
  const p = httpProxy.createProxyServer({ target: target });
  p.web(req, res);
});

// safe — constant target
const safeProxy = createProxyMiddleware({
  // ok: vygl.javascript.node-stdlib.ssrf-http-proxy
  target: "http://internal-api.example.com",
  changeOrigin: true,
});
app.use("/internal", safeProxy);

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.ssrf-http-proxy
const cfgProxy = httpProxy.createProxyServer({ target: settings.query.backend });

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records, a, b) {
  records.forEach((record, index) => {
    // ok: vygl.javascript.node-stdlib.ssrf-http-proxy
    proxy.web(a, b, { target: record.query.backend });
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const target = event.body.endpoint;
  // ruleid: vygl.javascript.node-stdlib.ssrf-http-proxy
  const p = httpProxy.createProxyServer({ target: target });
  p.web(event, context);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  const target = event.body.endpoint;
  // ok: vygl.javascript.node-stdlib.ssrf-http-proxy
  const p = httpProxy.createProxyServer({ target: target });
  p.web(event, context);
  });
}
