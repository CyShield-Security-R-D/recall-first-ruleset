const express = require("express");
const spawn = require("cross-spawn");

const app = express();

// ---- cross-spawn with shell:true — always injectable ----

app.get("/run", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn("bash", ["-c", req.query.cmd], { shell: true });
  res.end();
});

app.post("/convert", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn("sh", ["-c", `convert ${req.body.file} out.png`], { shell: true });
  res.end();
});

app.get("/list", (req, res) => {
  // ruleid: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn.sync("ls " + req.query.dir, [], { shell: true });
  res.end();
});

// ---- CLI / env source ----

function fromArgv() {
  const target = process.argv[2];
  // ruleid: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn("bash", ["-c", "nmap " + target], { shell: true });
}

// ---- safe variants: no shell:true ----

app.get("/safe-ping", (req, res) => {
  // ok: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn("ping", ["-c", "1", req.query.host]);
  res.end();
});

app.get("/safe-git", (req, res) => {
  // ok: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn("git", ["log", "--oneline"]);
  res.end();
});

app.get("/safe-numeric", (req, res) => {
  // ok: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn("bash", ["-c", "tail -n " + parseInt(req.query.n)], { shell: true });
  res.end();
});

// ---- source-shaped access on a NON-request object, outside any handler ----
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.cross-spawn-shell-injection
spawn("bash", ["-c", "backup " + settings.query.target], { shell: true });

module.exports = app;
