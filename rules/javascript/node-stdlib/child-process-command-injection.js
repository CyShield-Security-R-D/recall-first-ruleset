// --- precision audit (ownership) ---
// This block sits BEFORE child_process is loaded, i.e. it behaves like a file
// that never loads it: a bare `spawn` / `exec` here is some other function
// (cross-spawn's `spawn` is reported by cross-spawn-shell-injection, a query
// helper called `exec` is not a shell at all).
function vyglNotChildProcess(req, res, spawn, exec) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  spawn("bash", ["-c", req.query.cmd], { shell: true });
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  exec(req.query.statement, (err, rows) => res.end(String(rows)));
}
// --- end precision audit (ownership) ---

// Still before child_process is loaded: `.exec(...)` on a receiver that is not bound
// to the child_process module in this file is a regex, a database handle, a prepared
// statement or a worker pool, and an alias of such a method is not a shell either.
var vyglOther = { child: require("./child"), db: require("better-sqlite3") };
const vyglDbRun = vyglOther.db.exec;
function vyglFreeReceivers(req, res, regex, db, stmt, pool) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  regex.exec(req.query.q);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  db.exec(req.query.sql);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  stmt.exec(req.query.id);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  pool.exec(req.body.task);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  vyglOther.db.exec(req.query.sql);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  vyglOther.child.exec(req.query.sql);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  vyglDbRun(req.query.sql);
}

// Still before child_process is loaded: the shell function comes from a
// project-local wrapper module under its child_process name.
const { execSync } = require("../lib/shell");
function vyglWrapperModule(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  res.end(execSync("du -sh " + req.query.dir));
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  res.end(execSync("du -sh /var/tmp"));
}

const http = require("http");
const cp = require("child_process");
const { exec, execSync, spawn, spawnSync, execFile, execFileSync, fork } = require("child_process");

// ---- always-shell sinks (exec / execSync) ----

http
  .createServer((req, res) => {
    const url = new URL(req.url, "http://localhost");
    const host = url.searchParams.get("host");

    // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
    cp.exec("ping -c 1 " + host, (err, stdout) => res.end(stdout));
  })
  .listen(3000);

function handler(req, res) {
  const file = req.body.filename;

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  const out = execSync(`cat /var/data/${file}`);

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  spawn("sh", ["-c", "tar -czf out.tgz " + req.query.dir], { shell: true });

  res.end(out);
}

// ---- spawn/spawnSync/execFile/execFileSync with shell:true ----

function shellTrue(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  cp.spawnSync("ls " + req.query.path, [], { shell: true });

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  execFile("bash", ["-c", req.body.cmd], { shell: true });

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  execFileSync("bash", ["-c", req.params.cmd], { shell: true });

  res.end();
}

// ---- fork with tainted module path ----

function forkTainted(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  cp.fork(req.query.module, []);
}

// ---- CLI / process.argv source ----

function fromArgv() {
  const target = process.argv[2];
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  exec("nmap " + target);
}

// ---- process.env source ----

function fromEnv() {
  const host = process.env.TARGET_HOST;
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  execSync(`ssh ${host} uptime`);
}

// ---- headers source ----

function fromHeaders(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  execSync("git log --author=" + req.headers["x-author"]);
}

// ---- safe variants ----

function safeExecFile(req, res) {
  const file = req.body.filename;
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  const out = cp.execFile("cat", [file]);
  res.end(out);
}

function constantCommand(res) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  cp.exec("uptime", (err, stdout) => res.end(stdout));
}

function safeFork() {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  cp.fork("./worker.js", []);
}

function safeNumeric(req, res) {
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  cp.exec("kill -9 " + parseInt(req.query.pid));
  res.end();
}

// ---- source-shaped access on a NON-request object, outside any handler ----
// The old unanchored rule flagged these; the handler-anchored rule must not.
const settings = loadSettings();
// ok: vygl.javascript.node-stdlib.child-process-command-injection
cp.exec("backup " + settings.query.target);

module.exports = { handler, safeExecFile, constantCommand };

// Arity alone does not make a callback an HTTP handler: the first parameter of
// this collection callback merely has request-shaped property names.
function vyglNotARequestHandler(records) {
  records.forEach(async (record, index) => {
    // ok: vygl.javascript.node-stdlib.child-process-command-injection
    spawn("sh", ["-c", "tar -czf out.tgz " + record.query.dir], { shell: true });
  });
}

// AWS-Lambda-style handler: the request arrives as `event`, next to `context`.
exports.vyglLambdaHandler = async (event, context) => {
  const file = event.body.filename;

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  const out = execSync(`cat /var/data/${file}`);

  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  spawn("sh", ["-c", "tar -czf out.tgz " + event.query.dir], { shell: true });

  context.end(out);
};

// A collection callback over records that are merely called `event` is not a handler.
function vyglNotALambdaHandler(calendarEvents) {
  calendarEvents.forEach(async (event, index) => {
  const file = event.body.filename;

  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  const out = execSync(`cat /var/data/${file}`);

  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  spawn("sh", ["-c", "tar -czf out.tgz " + event.query.dir], { shell: true });

  context.end(out);
  });
}

// ---- child_process reached through an alias chain established in this file ----

// held in an object property and called through it
var VyglNode = { child: require("child_process"), fs: require("fs"), db: require("./db") };
function vyglObjectProperty(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  VyglNode.child.exec("lsof -F n -- " + req.query.paths, {}, () => res.end());
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  VyglNode.child.spawnSync("ls " + req.query.path, [], { shell: true });
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  VyglNode.child.exec("lsof -F n", {}, () => res.end());
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  VyglNode.db.exec(req.query.sql);
}

// assigned to `this` in the constructor, called in a method
class VyglRunner {
  constructor(db) {
    this.cp = require("node:child_process");
    this.db = db;
  }
  mount(app) {
    app.get("/show", (req, res) => {
      // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
      res.end(this.cp.execSync("git show " + req.query.rev));
    });
    app.get("/find", (req, res) => {
      // ok: vygl.javascript.node-stdlib.child-process-command-injection
      res.end(this.db.exec(req.query.sql));
    });
  }
}

// exec / execSync under another name
const vyglRun = cp.exec;
const { exec: vyglSh, execFile: vyglExecFile } = require("child_process");
const vyglExecAsync = require("util").promisify(cp.exec);
const vyglQuery = VyglNode.db.exec;
async function vyglAliases(req, res) {
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  vyglRun("git checkout " + req.query.branch);
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  vyglSh("git checkout " + req.query.branch);
  // ruleid: vygl.javascript.node-stdlib.child-process-command-injection
  await vyglExecAsync("git checkout " + req.query.branch);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  vyglRun("git status");
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  vyglExecFile("git", ["checkout", req.query.branch]);
  // ok: vygl.javascript.node-stdlib.child-process-command-injection
  vyglQuery(req.query.sql);
}
