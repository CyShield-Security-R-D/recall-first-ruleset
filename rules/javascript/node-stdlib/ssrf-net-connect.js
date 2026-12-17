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
