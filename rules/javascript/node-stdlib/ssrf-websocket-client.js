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
