const express = require("express");
const cmd = require("node-cmd");

const app = express();

// ---- cmd.run — always-shell ----

app.get("/ping", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.run("ping -c 1 " + req.query.host, (err, data) => res.end(data));
});

app.post("/convert", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.run(`convert ${req.body.file} output.png`);
  res.end();
});

// ---- cmd.get ----

app.get("/stat", async (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.get("stat " + req.query.path, (err, data) => res.end(data));
});

app.get("/cat", (req, res) => {
  const file = req.params.filename;
  // ruleid: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.get(`cat ${file}`, (err, data) => res.end(data));
});

// ---- cmd.runSync ----

app.post("/build", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.runSync("make " + req.body.target);
  res.end();
});

// ---- CLI / env source ----

function fromArgv() {
  const target = process.argv[2];
  // ruleid: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.run("nmap " + target);
}

// ---- safe variants: constant string ----

app.get("/uptime", (req, res) => {
  // ok: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.run("uptime", (err, data) => res.end(data));
});

app.get("/version", (req, res) => {
  // ok: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.get("node --version", (err, data) => res.end(data));
});

app.get("/safe-numeric", (req, res) => {
  // ok: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.run("tail -n " + parseInt(req.query.n) + " app.log");
  res.end();
});

// ---- source-shaped access on a NON-request object, outside any handler ----
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.node-cmd-injection
cmd.run("backup " + settings.query.target);

module.exports = app;
