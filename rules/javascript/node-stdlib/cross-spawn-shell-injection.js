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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.cross-spawn-shell-injection
    spawn("bash", ["-c", record.query.cmd], { shell: true });
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn("sh", ["-c", `convert ${event.body.file} out.png`], { shell: true });
  context.end();
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.node-stdlib.cross-spawn-shell-injection
  spawn("sh", ["-c", `convert ${event.body.file} out.png`], { shell: true });
  context.end();
  });
}
