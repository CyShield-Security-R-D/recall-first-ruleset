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

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.node-cmd-injection
    cmd.run("ping -c 1 " + record.query.host, (err, data) => res.end(data));
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  // ruleid: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.run(`convert ${event.body.file} output.png`);
  context.end();
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  // ok: vygl.javascript.node-stdlib.node-cmd-injection
  cmd.run(`convert ${event.body.file} output.png`);
  context.end();
  });
}
