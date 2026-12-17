const express = require("express");
const cp = require("child_process");
const { exec, execSync, spawn, spawnSync, execFile, execFileSync, fork } = require("child_process");
const app = express();

// ---- always-shell sinks ----

app.get("/ping", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  cp.exec("ping -c 1 " + req.query.host, (e, out) => res.send(out));
});

app.post("/convert", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  cp.execSync(`convert ${req.body.file} out.png`);
  res.end();
});

// ---- spawn/spawnSync with shell:true ----

app.post("/run", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  spawn("bash", ["-c", req.body.cmd], { shell: true });
  res.end();
});

app.get("/list", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  spawnSync("ls " + req.query.dir, [], { shell: true });
  res.end();
});

// ---- execFile/execFileSync with shell:true ----

app.post("/exec-file-shell", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  execFile("bash", ["-c", req.body.script], { shell: true });
  res.end();
});

app.post("/exec-file-sync-shell", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  execFileSync("sh", ["-c", req.body.cmd], { shell: true });
  res.end();
});

// ---- fork with tainted module path ----

app.post("/fork", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  cp.fork(req.body.worker, []);
  res.end();
});

// ---- cookies / headers sources ----

app.get("/cookie-cmd", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  exec("id " + req.cookies.user);
  res.end();
});

app.get("/header-cmd", (req, res) => {
  // ruleid: vygl.javascript.express.command-injection
  execSync("git log --author=" + req.headers["x-author"]);
  res.end();
});

// ---- safe variants ----

app.get("/safe", (req, res) => {
  // ok: vygl.javascript.express.command-injection
  cp.execFile("ping", ["-c", "1", req.query.host], (e, out) => res.send(out));
});

app.get("/safe-static", (req, res) => {
  // ok: vygl.javascript.express.command-injection
  cp.exec("uptime", (e, out) => res.send(out));
});

app.get("/safe-spawn-array", (req, res) => {
  // ok: vygl.javascript.express.command-injection
  spawn("git", ["log", "--oneline"]);
  res.end();
});

app.get("/safe-numeric", (req, res) => {
  // ok: vygl.javascript.express.command-injection
  cp.exec("tail -n " + parseInt(req.query.n) + " app.log");
  res.end();
});

app.get("/safe-numeric-coerce", (req, res) => {
  // ok: vygl.javascript.express.command-injection
  cp.exec("kill -9 " + Number(req.body.pid));
  res.end();
});

// ---- source-shaped access on a NON-request object, outside any handler ----
// The old unanchored rule flagged these; the handler-anchored rule must not.
const settings = loadSettings();
// ok: vygl.javascript.express.command-injection
cp.exec("backup " + settings.query.target);

function runJob(job) {
  // ok: vygl.javascript.express.command-injection
  cp.execSync("process " + job.body.file);
}
