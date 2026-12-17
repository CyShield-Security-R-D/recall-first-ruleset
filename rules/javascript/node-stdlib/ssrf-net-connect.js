const net = require("net");
const tls = require("tls");
const express = require("express");
const app = express();

const ALLOWED_HOSTS = new Set(["db.internal.example.com"]);

// net.connect with user-controlled host
app.get("/tcp-proxy", (req, res) => {
  const host = req.query.host;
  const port = parseInt(req.query.port, 10);
  // ruleid: vygl.javascript.node-stdlib.ssrf-net-connect
  const socket = net.connect(port, host);
  socket.pipe(res);
});

// net.createConnection with options object
app.post("/relay", (req, res) => {
  const opts = { host: req.body.host, port: 8080 };
  // ruleid: vygl.javascript.node-stdlib.ssrf-net-connect
  const conn = net.createConnection(opts);
  conn.on("data", (d) => res.send(d));
});

// tls.connect with user-controlled host
app.get("/tls-tunnel", (req, res) => {
  const host = req.params.target;
  // ruleid: vygl.javascript.node-stdlib.ssrf-net-connect
  const socket = tls.connect(443, host, { rejectUnauthorized: true });
  socket.on("data", (d) => res.send(d));
});

// safe — constant host
function safeDbConnect() {
  // ok: vygl.javascript.node-stdlib.ssrf-net-connect
  const socket = net.connect(5432, "db.internal.example.com");
  socket.on("connect", () => socket.end());
}

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.ssrf-net-connect
const cfgSocket = net.connect(settings.query.port, settings.query.host);

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach((record, index) => {
    // ok: vygl.javascript.node-stdlib.ssrf-net-connect
    const s = net.connect(record.query.port, record.query.host);
    s.end();
  });
}

// Koa middleware: `ctx.query` / `ctx.params` are request data just like
// Express `req.query` / `req.params`.
const vyglKoaMiddleware = async (ctx, next) => {
  // ruleid: vygl.javascript.node-stdlib.ssrf-net-connect
  net.connect(443, ctx.query.target);
  await next();
};

// A two-parameter callback whose first parameter is neither a request nor a
// context object.
function vyglNotAContext(jobs) {
  jobs.forEach(async (job, done) => {
    // ok: vygl.javascript.node-stdlib.ssrf-net-connect
    net.connect(443, job.query.target);
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const { port, host } = JSON.parse(event.body);
  // ruleid: vygl.javascript.node-stdlib.ssrf-net-connect
  const socket = net.connect(port, host);
  return { statusCode: 200 };
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
    // ok: vygl.javascript.node-stdlib.ssrf-net-connect
    const socket = net.connect(event.body.port, event.body.host);
  });
}
