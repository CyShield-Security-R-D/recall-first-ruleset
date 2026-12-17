const express = require("express");
const { Client } = require("ssh2");

const app = express();

// ---- ssh2 conn.exec with tainted command ----

app.post("/remote-run", (req, res) => {
  const conn = new Client();
  conn.on("ready", () => {
    // ruleid: vygl.javascript.node-stdlib.ssh2-exec-injection
    conn.exec("ls " + req.body.path, (err, stream) => {
      stream.on("data", (data) => res.write(data));
      stream.on("close", () => { conn.end(); res.end(); });
    });
  });
  conn.connect({ host: "10.0.0.1", port: 22, username: "deploy" });
});

app.get("/remote-stat", (req, res) => {
  const conn = new Client();
  const file = req.query.filename;
  conn.on("ready", () => {
    // ruleid: vygl.javascript.node-stdlib.ssh2-exec-injection
    conn.exec(`stat ${file}`, (err, stream) => {
      stream.on("data", (data) => res.write(data));
      stream.on("close", () => { conn.end(); res.end(); });
    });
  });
  conn.connect({ host: "10.0.0.1", port: 22, username: "deploy" });
});

app.post("/remote-convert", (req, res) => {
  const conn = new Client();
  conn.on("ready", () => {
    // ruleid: vygl.javascript.node-stdlib.ssh2-exec-injection
    conn.exec(`convert ${req.params.file} out.png`);
  });
  conn.connect({ host: "10.0.0.1", port: 22, username: "deploy" });
  res.end();
});

// ---- CLI / env source ----

function fromArgv() {
  const conn = new Client();
  const target = process.argv[2];
  conn.on("ready", () => {
    // ruleid: vygl.javascript.node-stdlib.ssh2-exec-injection
    conn.exec("nmap " + target);
  });
}

// ---- safe variants: constant command ----

app.get("/remote-uptime", (req, res) => {
  const conn = new Client();
  conn.on("ready", () => {
    // ok: vygl.javascript.node-stdlib.ssh2-exec-injection
    conn.exec("uptime", (err, stream) => {
      stream.on("data", (data) => res.write(data));
      stream.on("close", () => { conn.end(); res.end(); });
    });
  });
  conn.connect({ host: "10.0.0.1", port: 22, username: "deploy" });
});

app.get("/remote-numeric", (req, res) => {
  const conn = new Client();
  conn.on("ready", () => {
    // ok: vygl.javascript.node-stdlib.ssh2-exec-injection
    conn.exec("kill -9 " + parseInt(req.query.pid));
  });
  conn.connect({ host: "10.0.0.1", port: 22, username: "deploy" });
});

// ---- source-shaped access on a NON-request object, outside any handler ----
const settings = loadSettings();
const bgConn = new Client();
bgConn.on("ready", () => {
  // ok: vygl.javascript.node-stdlib.ssh2-exec-injection
  bgConn.exec("backup " + settings.query.target);
});

module.exports = app;
