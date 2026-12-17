// --- review pass 2: an inline route registration is framework evidence even
// before/without an express import (route modules that receive `app`) ---
module.exports.mount = function (app) {
  app.post("/review-gate", requireLogin, (q, s) => {
    // ruleid: vygl.javascript.express.command-injection
    child_process.exec("ping -c 1 " + q.query.host, (e, out) => s.send(out));
  });
};

// --- precision audit (framework gate) ---
// This block sits BEFORE the framework is required: CommonJS code that does not
// use express. The old gate alternative `require ...` matched any CommonJS file.
const gateProbeDep = require("lodash");
function gateProbe(request, out) {
  // ok: vygl.javascript.express.command-injection
  child_process.exec("ls " + request.params.dir);
}
// --- end precision audit (framework gate) ---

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

// --- precision audit ---
// A two-parameter callback is not an Express handler: `comment.body` is a
// field of a domain object, not the HTTP request body.
function summarise(comments) {
  return comments.map((comment, index) => {
    // ok: vygl.javascript.express.command-injection
    cp.exec("git log --grep " + comment.body);
    return index;
  });
}

// --- review pass: inline registration behind middleware, request parameter not conventionally named ---
app.get("/mw-ping", requireLogin, (q, s) => {
  // ruleid: vygl.javascript.express.command-injection
  cp.exec("ping -c 1 " + q.query.host, (e, out) => s.send(out));
});

// --- review pass 2: router.route(path).verb(handler) with unconventional parameter names ---
router.route("/review-chain").get(listAll).post((q, s) => {
  // ruleid: vygl.javascript.express.command-injection
  cp.exec("ping -c 1 " + q.query.host, (e, out) => s.send(out));
});

// --- review pass 3: inline handler passed through a wrapper, parameters not called req/res ---
router.get('/review-wrapped', requireLogin, catchAsync((q, s) => {
  // ruleid: vygl.javascript.express.command-injection
  cp.exec("ping -c 1 " + q.query.host, (e, out) => s.send(out));
}));
// a wrapped callback outside a route registration is not a request handler
queue.process('review-job', catchAsync((job, done) => {
  // ok: vygl.javascript.express.command-injection
  cp.exec("ping -c 1 " + job.query.host, (e, out) => done.send(out));
}));

// --- AWS-Lambda-style handler: `(event, context)` receives the HTTP request as `event` ---
exports.lambdaHandler = async (event, context) => {
  const payload = JSON.parse(event.body);
  // ruleid: vygl.javascript.express.command-injection
  cp.exec("ping -c 1 " + payload.host);
};

// an `(event, index)` collection callback of the same shape is not a handler
auditEvents.forEach(async (event, index) => {
  const payload = JSON.parse(event.body);
  // ok: vygl.javascript.express.command-injection
  cp.exec("ping -c 1 " + payload.host);
});
