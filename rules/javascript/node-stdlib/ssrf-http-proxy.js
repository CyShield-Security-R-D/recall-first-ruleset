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
