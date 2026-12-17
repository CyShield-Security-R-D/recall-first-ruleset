const http = require("http");
const https = require("https");
const express = require("express");
const undici = require("undici");
const got = require("got");
const app = express();

const ALLOWED = new Set(["api.internal.example.com"]);

app.get("/fetch", (req, res) => {
  const target = req.query.url;
  // ruleid: vygl.javascript.node-stdlib.http-ssrf
  http.get(target, (r) => r.pipe(res));
});

app.post("/proxy", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.http-ssrf
  https.request(req.body.endpoint, (r) => r.pipe(res)).end();
});

app.get("/preview", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.http-ssrf
  const r = await fetch(req.query.link);
  res.json(await r.json());
});

app.get("/undici-req", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.http-ssrf
  const { body } = await undici.request(req.query.target);
  res.send(await body.text());
});

app.get("/got-req", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.http-ssrf
  const r = await got.get(req.params.url);
  res.send(r.body);
});

app.get("/undici-stream", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.http-ssrf
  await undici.stream(req.query.endpoint, { method: "GET" }, () => res);
});

app.get("/safe-fetch", (req, res) => {
  const host = req.query.host;
  if (!ALLOWED.has(host)) {
    return res.status(400).end("forbidden host");
  }
  // ok: vygl.javascript.node-stdlib.http-ssrf
  https.get("https://api.internal.example.com/status", (r) => r.pipe(res));
});

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.http-ssrf
http.get(settings.query.url, (r) => r.pipe(process.stdout));

module.exports = app;
