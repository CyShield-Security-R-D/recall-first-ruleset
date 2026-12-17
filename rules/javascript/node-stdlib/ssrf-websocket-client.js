const WebSocket = require("ws");
const io = require("socket.io-client");
const express = require("express");
const app = express();

const ALLOWED = new Set(["wss://internal.example.com"]);

// ws WebSocket from query param
app.get("/ws-proxy", (req, res) => {
  const target = req.query.url;
  // ruleid: vygl.javascript.node-stdlib.ssrf-websocket-client
  const ws = new WebSocket(target);
  ws.on("message", (d) => res.send(d));
});

// socket.io-client io() from body
app.post("/sio-proxy", (req, res) => {
  const endpoint = req.body.endpoint;
  // ruleid: vygl.javascript.node-stdlib.ssrf-websocket-client
  const socket = io(endpoint, { transports: ["websocket"] });
  socket.on("data", (d) => res.json(d));
});

// io.connect alias from params
app.get("/sio-connect", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.ssrf-websocket-client
  const socket = io.connect(req.params.host);
  socket.on("data", (d) => res.json(d));
});

// safe — constant URL, no user input
function safePeer() {
  // ok: vygl.javascript.node-stdlib.ssrf-websocket-client
  const ws = new WebSocket("wss://internal.example.com/feed");
  ws.on("open", () => ws.send("hello"));
}

// --- source-shaped access on a NON-request object, outside any handler ---
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.ssrf-websocket-client
const cfgWs = new WebSocket(settings.query.url);

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.ssrf-websocket-client
    const socket = io.connect(record.params.host);
  });
}

// Koa middleware: `ctx.query` / `ctx.params` are request data just like
// Express `req.query` / `req.params`.
const vyglKoaMiddleware = async (ctx, next) => {
  // ruleid: vygl.javascript.node-stdlib.ssrf-websocket-client
  new WebSocket(ctx.query.target);
  await next();
};

// A two-parameter callback whose first parameter is neither a request nor a
// context object.
function vyglNotAContext(jobs) {
  jobs.forEach(async (job, done) => {
    // ok: vygl.javascript.node-stdlib.ssrf-websocket-client
    new WebSocket(job.query.target);
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const { target } = JSON.parse(event.body);
  // ruleid: vygl.javascript.node-stdlib.ssrf-websocket-client
  const ws = new WebSocket(target);
  return { statusCode: 200 };
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
    // ok: vygl.javascript.node-stdlib.ssrf-websocket-client
    const ws = new WebSocket(event.body.target);
  });
}
