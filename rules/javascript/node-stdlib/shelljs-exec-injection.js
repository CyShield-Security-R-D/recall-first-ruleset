const express = require("express");
const shell = require("shelljs");
const sh = require("shelljs");

const app = express();

// ---- always-shell: shelljs.exec via named import ----

app.get("/ping", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.shelljs-exec-injection
  const out = shell.exec("ping -c 1 " + req.query.host);
  res.end(out.stdout);
});

app.post("/convert", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.shelljs-exec-injection
  sh.exec(`convert ${req.body.file} output.png`);
  res.end();
});

// ---- template literal with params ----

app.get("/compress", (req, res) => {
  const dir = req.params.dir;
  // ruleid: vygl.javascript.node-stdlib.shelljs-exec-injection
  shell.exec(`tar -czf /tmp/out.tgz ${dir}`);
  res.end();
});

// ---- CLI / env source ----

function fromArgv() {
  const target = process.argv[2];
  // ruleid: vygl.javascript.node-stdlib.shelljs-exec-injection
  shell.exec("nmap " + target);
}

function fromEnv() {
  const host = process.env.TARGET_HOST;
  // ruleid: vygl.javascript.node-stdlib.shelljs-exec-injection
  shell.exec(`ssh ${host} uptime`);
}

// ---- safe variant: constant string ----

app.get("/uptime", (req, res) => {
  // ok: vygl.javascript.node-stdlib.shelljs-exec-injection
  const out = shell.exec("uptime");
  res.end(out.stdout);
});

app.get("/safe-numeric", (req, res) => {
  // ok: vygl.javascript.node-stdlib.shelljs-exec-injection
  shell.exec("tail -n " + parseInt(req.query.n) + " app.log");
  res.end();
});

// ---- source-shaped access on a NON-request object, outside any handler ----
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.shelljs-exec-injection
shell.exec("backup " + settings.query.target);

module.exports = app;
