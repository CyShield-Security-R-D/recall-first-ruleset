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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.http-ssrf
    https.request(record.body.endpoint, (r) => r.pipe(res)).end();
  });
}

// Koa middleware: `ctx.query` / `ctx.params` are request data just like
// Express `req.query` / `req.params`.
const vyglKoaMiddleware = async (ctx, next) => {
  // ruleid: vygl.javascript.node-stdlib.http-ssrf
  http.get(ctx.query.target, (r) => r.resume());
  await next();
};

// A two-parameter callback whose first parameter is neither a request nor a
// context object.
function vyglNotAContext(jobs) {
  jobs.forEach(async (job, done) => {
    // ok: vygl.javascript.node-stdlib.http-ssrf
    http.get(job.query.target, (r) => r.resume());
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const { target } = JSON.parse(event.body);
  // ruleid: vygl.javascript.node-stdlib.http-ssrf
  http.get(target, (r) => r.resume());
  return { statusCode: 200 };
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
    // ok: vygl.javascript.node-stdlib.http-ssrf
    http.get(event.body.target, (r) => r.resume());
  });
}
