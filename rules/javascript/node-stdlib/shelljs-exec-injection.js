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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.shelljs-exec-injection
    const out = shell.exec("ping -c 1 " + record.query.host);
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.node-stdlib.shelljs-exec-injection
  sh.exec(`convert ${event.body.file} output.png`);
  context.end();
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.node-stdlib.shelljs-exec-injection
  sh.exec(`convert ${event.body.file} output.png`);
  context.end();
  });
}
